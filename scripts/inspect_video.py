#!/usr/bin/env python3
"""
inspect_video.py — Post-render Quality Control inspector using ffprobe & ffmpeg.

Checks:
  - Codec, resolution, duration, bitrate, FPS (warns if < 60 fps!)
  - Audio stream presence, sample rate, integrated loudness (target -14 LUFS), true peak (no clipping)
  - Black frame detection & frozen frame detection
  - Optional cue-sheet verification (no Anime & Memes SFX, all files exist)
  - Generates a timestamped contact sheet (`inspect_contact.png`) for visual review

Usage:
    python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def parse_fps(rate_str: str) -> float:
    if not rate_str or rate_str == "0/0":
        return 0.0
    if "/" in rate_str:
        a, b = rate_str.split("/", 1)
        return float(a) / float(b) if float(b) != 0 else 0.0
    return float(rate_str)


def main():
    parser = argparse.ArgumentParser(description="Inspect rendered motionai video & SFX quality")
    parser.add_argument("video", help="Path to rendered MP4 video")
    parser.add_argument("--cues", type=str, default=None, help="Optional sfx-cues.json to audit")
    parser.add_argument("--out", type=str, default="qc_report", help="Output folder for QC report & contact sheet")
    parser.add_argument("--min-fps", type=float, default=60.0, help="Target minimum FPS (default: 60)")
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("ERROR: ffmpeg & ffprobe are required. Run: python scripts/setup_env.py", file=sys.stderr)
        sys.exit(1)

    video = Path(args.video).resolve()
    if not video.exists():
        print(f"ERROR: Video not found: {video}", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    issues = []
    warnings = []

    # 1. ffprobe stream info
    probe = run([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(video),
    ])
    if probe.returncode != 0:
        print(f"ERROR: ffprobe failed: {probe.stderr}", file=sys.stderr)
        sys.exit(1)

    meta = json.loads(probe.stdout)
    vstream = next((s for s in meta.get("streams", []) if s.get("codec_type") == "video"), None)
    astream = next((s for s in meta.get("streams", []) if s.get("codec_type") == "audio"), None)
    fmt = meta.get("format", {})
    duration = float(fmt.get("duration", 0.0))

    if not vstream:
        issues.append("No video stream found!")
        fps = 0.0
        width = height = 0
        vcodec = "none"
    else:
        fps = round(parse_fps(vstream.get("avg_frame_rate") or vstream.get("r_frame_rate", "0/1")), 2)
        width = int(vstream.get("width", 0))
        height = int(vstream.get("height", 0))
        vcodec = vstream.get("codec_name", "unknown")
        if fps < args.min_fps:
            warnings.append(f"Frame rate is {fps} fps (target >= {args.min_fps:.0f} fps for smooth SaaS motion).")

    audio_info = {"present": bool(astream)}
    if not astream:
        issues.append("No audio stream found — SFX mix is missing!")
    else:
        audio_info["codec"] = astream.get("codec_name")
        audio_info["sample_rate"] = int(astream.get("sample_rate", 0))
        audio_info["channels"] = int(astream.get("channels", 0))

        # 2. Loudness / True Peak check via ebur128
        loud = run([
            "ffmpeg", "-hide_banner", "-nostats", "-i", str(video),
            "-af", "ebur128=peak=true", "-f", "null", "-",
        ])
        lufs_matches = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", loud.stderr)
        peak_matches = re.findall(r"Peak:\s*(-?[\d.]+)\s*dBFS", loud.stderr)
        if lufs_matches:
            lufs = float(lufs_matches[-1])
            audio_info["integrated_lufs"] = lufs
            if not -15.5 <= lufs <= -12.5:
                issues.append(f"Integrated loudness is {lufs:.1f} LUFS; expected -14 LUFS ±1.5 LU.")
        else:
            issues.append("Could not measure integrated loudness from the audio stream.")
        if peak_matches:
            peak = float(peak_matches[-1])
            audio_info["true_peak_dbtp"] = peak
            if peak > -1.0:
                issues.append(f"Audio peak near/at clipping ({peak:.1f} dBFS; target <= -1.0 dBTP).")
        else:
            issues.append("Could not measure audio true peak.")

    # 3. Black frame & freeze detection
    bf = run([
        "ffmpeg", "-hide_banner", "-i", str(video),
        "-vf", "blackdetect=d=0.2:pix_th=0.05,freezedetect=n=-60dB:d=2.5",
        "-an", "-f", "null", "-",
    ])
    black_hits = re.findall(r"black_start:([\d.]+)\s+black_end:([\d.]+)", bf.stderr)
    freeze_hits = re.findall(r"lavfi\.freezedetect\.freeze_start:\s*([\d.]+)", bf.stderr)
    if black_hits:
        warnings.append(f"Detected {len(black_hits)} black segment(s): {black_hits[:5]}")
    if freeze_hits:
        warnings.append(f"Detected {len(freeze_hits)} frozen/static segment(s) (>2.5s) starting at: {freeze_hits[:5]}")

    # 4. Generate timestamped 4x4 contact sheet
    contact_path = out_dir / "inspect_contact.png"
    sample_fps = max(0.2, 16.0 / max(duration, 1.0))
    cs = run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-i", str(video),
        "-vf", f"fps={sample_fps:.4f},scale=480:-2,drawtext=text='%{{pts\\:hms}}':x=10:y=10:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.65,tile=4x4:padding=6:margin=6",
        "-frames:v", "1",
        str(contact_path),
    ])
    if cs.returncode != 0 or not contact_path.exists():
        # Fallback without drawtext if fontconfig missing
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-i", str(video),
            "-vf", f"fps={sample_fps:.4f},scale=480:-2,tile=4x4:padding=6:margin=6",
            "-frames:v", "1",
            str(contact_path),
        ])

    # 5. Optional cue-sheet audit
    cue_audit = None
    if args.cues and Path(args.cues).exists():
        cues_data = json.loads(Path(args.cues).read_text(encoding="utf-8"))
        cues = cues_data.get("cues", [])
        meme_cues = [c["path"] for c in cues if "anime & memes" in str(c.get("path", "")).lower()]
        if meme_cues:
            issues.append(f"Cue sheet contains Meme/Anime SFX: {meme_cues}")
        sfx_root = (Path(__file__).resolve().parent.parent / "SFX").resolve()
        missing_or_outside = []
        for cue in cues:
            raw = str(cue.get("path", ""))
            candidates = [Path(raw), Path(args.cues).resolve().parent / raw, sfx_root / raw]
            found = False
            for candidate in candidates:
                try:
                    resolved = candidate.resolve(strict=True)
                    resolved.relative_to(sfx_root)
                except (FileNotFoundError, OSError, ValueError):
                    continue
                if resolved.is_file():
                    found = True
                    break
            if not found:
                missing_or_outside.append(raw)
        if missing_or_outside:
            issues.append(f"Cue paths missing or outside SFX/: {missing_or_outside}")
        cue_audit = {"total_cues": len(cues), "meme_cues": len(meme_cues), "missing_or_outside_sfx": missing_or_outside}

    summary = {
        "video": str(video),
        "duration_sec": round(duration, 2),
        "resolution": f"{width}x{height}",
        "fps": fps,
        "video_codec": vcodec,
        "audio": audio_info,
        "black_segments": black_hits,
        "freeze_starts": freeze_hits,
        "cue_audit": cue_audit,
        "contact_sheet": str(contact_path) if contact_path.exists() else None,
        "issues": issues,
        "warnings": warnings,
        "status": "FAIL" if issues else ("PASS_WITH_WARNINGS" if warnings else "PASS"),
    }

    summary_path = out_dir / "inspect_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("=" * 60)
    print(f"motionai QC REPORT: {summary['status']}")
    print("=" * 60)
    print(f"  File:       {video.name}")
    print(f"  Duration:   {summary['duration_sec']}s | {summary['resolution']} @ {summary['fps']} fps ({vcodec})")
    if audio_info.get("present"):
        print(f"  Audio:      {audio_info.get('codec')} {audio_info.get('sample_rate')}Hz | LUFS: {audio_info.get('integrated_lufs')} | True peak: {audio_info.get('true_peak_dbtp')} dBTP")
    else:
        print("  Audio:      MISSING!")
    print(f"  Contact:    {contact_path}")
    for e in issues:
        print(f"  [ERROR]     {e}")
    for w in warnings:
        print(f"  [WARN]      {w}")
    print(f"  Report:     {summary_path}")

    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
