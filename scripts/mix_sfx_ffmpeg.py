#!/usr/bin/env python3
"""
mix_sfx_ffmpeg.py — Mix real local SFX files from SFX/ using ffmpeg.

NO synthesized primary SFX. Every sound comes from an actual file in SFX/,
trimmed, faded, panned, volume-balanced, mixed on an exact timeline, and
loudness-normalized to -14 LUFS (true peak <= -1.0 dBTP).

Cue sheet JSON format (`sfx-cues.json`):
{
  "duration": 30.0,
  "cues": [
    {
      "path": "SFX/Ui Sound Effects/UI Premium Open.wav",
      "time": 0.15,
      "gain": 0.85,
      "pan": 0.0,
      "trim_start": 0.0,
      "trim_end": 1.2,
      "fade_in": 0.008,
      "fade_out": 0.08,
      "label": "Hero UI reveal"
    }
  ]
}

Usage:
    python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --out mixed_audio.wav
    python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --video silent_60fps.mp4 --out final.mp4
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent


def resolve_sfx_path(raw: str, base_dir: Path) -> Path:
    p = Path(raw)
    candidates = [
        p,
        base_dir / p,
        SKILL_ROOT / p,
        SKILL_ROOT / "SFX" / p,
    ]
    for c in candidates:
        if c.exists() and c.is_file():
            return c.resolve()
    raise FileNotFoundError(f"SFX file not found: {raw}")


def validate_cues(cues: list[dict], duration: float, allow_meme: bool = False):
    warnings = []
    # Check simultaneous active events (rough onset clustering within 0.18s)
    times = sorted(float(c.get("time", 0)) for c in cues)
    for i in range(len(times)):
        cluster = [t for t in times if 0 <= t - times[i] <= 0.18]
        if len(cluster) > 2:
            warnings.append(f"More than 2 SFX start near t={times[i]:.2f}s ({len(cluster)} cues)")
            break

    for idx, c in enumerate(cues):
        t = float(c.get("time", 0))
        if t < 0 or t >= duration:
            raise ValueError(f"Cue #{idx} time {t}s is outside video duration 0..{duration}s")
        p_str = str(c.get("path", ""))
        if not allow_meme and "anime & memes" in p_str.lower():
            raise ValueError(
                f"Cue #{idx} uses Anime & Memes SFX ({p_str}). Refusing for pro video unless --allow-meme is passed."
            )
    return warnings


def main():
    parser = argparse.ArgumentParser(description="Mix real SFX/ audio files with ffmpeg")
    parser.add_argument("--cues", required=True, help="Path to JSON cue sheet")
    parser.add_argument("--duration", type=float, default=None, help="Override total duration (seconds)")
    parser.add_argument("--video", type=str, default=None, help="Optional silent video MP4 to mux audio into")
    parser.add_argument("--out", required=True, help="Output .wav or .mp4 file")
    parser.add_argument("--target-lufs", type=float, default=-14.0, help="Target integrated LUFS (default: -14)")
    parser.add_argument("--allow-meme", action="store_true", help="Allow Anime & Memes category")
    parser.add_argument("--dry-run", action="store_true", help="Print ffmpeg command without executing")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("ERROR: ffmpeg is not installed or not in PATH. Run: python scripts/setup_env.py", file=sys.stderr)
        sys.exit(1)

    cues_path = Path(args.cues).resolve()
    with open(cues_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    duration = float(args.duration if args.duration is not None else data.get("duration", 0))
    cues = data.get("cues", [])
    if duration <= 0:
        print("ERROR: duration must be > 0 (pass --duration or set 'duration' in cue sheet)", file=sys.stderr)
        sys.exit(1)
    if not cues:
        print("ERROR: cue sheet has no cues!", file=sys.stderr)
        sys.exit(1)

    warnings = validate_cues(cues, duration, allow_meme=args.allow_meme)
    for w in warnings:
        print(f"  [WARN] {w}")

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning"]

    # Base silent bed guarantees exact timeline duration
    cmd += ["-f", "lavfi", "-t", f"{duration:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]

    filter_parts = ["[0:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[base]"]
    mix_inputs = ["[base]"]

    for i, cue in enumerate(cues, start=1):
        sfx_file = resolve_sfx_path(cue["path"], cues_path.parent)
        cmd += ["-i", str(sfx_file)]

        t_start = max(0.0, float(cue.get("time", 0.0)))
        delay_ms = int(round(t_start * 1000))
        gain = max(0.0, min(2.0, float(cue.get("gain", 0.75))))
        pan = max(-1.0, min(1.0, float(cue.get("pan", 0.0))))
        trim_s = cue.get("trim_start")
        trim_e = cue.get("trim_end")
        fade_in = max(0.0, float(cue.get("fade_in", 0.008)))
        fade_out = max(0.0, float(cue.get("fade_out", 0.06)))

        chain = ["aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo"]
        if trim_s is not None or trim_e is not None:
            t_args = []
            if trim_s is not None:
                t_args.append(f"start={float(trim_s):.4f}")
            if trim_e is not None:
                t_args.append(f"end={float(trim_e):.4f}")
            chain.append("atrim=" + ":".join(t_args))
            chain.append("asetpts=PTS-STARTPTS")

        # Gentle fade-in prevents digital clicks
        if fade_in > 0:
            chain.append(f"afade=t=in:st=0:d={fade_in:.4f}")
        if fade_out > 0 and trim_e is not None:
            dur_clip = max(0.05, float(trim_e) - float(trim_s or 0.0))
            fo_start = max(0.0, dur_clip - fade_out)
            chain.append(f"afade=t=out:st={fo_start:.4f}:d={fade_out:.4f}")

        # Constant-power-like stereo pan via pan filter
        left_g = min(1.0, 1.0 - max(0.0, pan))
        right_g = min(1.0, 1.0 + min(0.0, pan))
        chain.append(f"pan=stereo|c0={left_g:.3f}*c0|c1={right_g:.3f}*c1")
        chain.append(f"volume={gain:.3f}")
        if delay_ms > 0:
            chain.append(f"adelay={delay_ms}|{delay_ms}")

        label = f"s{i}"
        filter_parts.append(f"[{i}:a]{','.join(chain)}[{label}]")
        mix_inputs.append(f"[{label}]")

    # Mix without auto-attenuating (normalize=0), then protect peaks + loudnorm
    n_in = len(mix_inputs)
    filter_parts.append(
        f"{''.join(mix_inputs)}amix=inputs={n_in}:duration=first:dropout_transition=0:normalize=0,"
        f"alimiter=limit=0.95,"
        f"loudnorm=I={args.target_lufs:.1f}:TP=-1.0:LRA=11,"
        f"atrim=0:{duration:.3f}[outa]"
    )

    filter_complex = ";".join(filter_parts)
    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if args.video:
        vid_path = Path(args.video).resolve()
        if not vid_path.exists():
            print(f"ERROR: Video file not found: {vid_path}", file=sys.stderr)
            sys.exit(1)
        vid_idx = len(cues) + 1
        cmd += [
            "-i", str(vid_path),
            "-filter_complex", filter_complex,
            "-map", f"{vid_idx}:v:0",
            "-map", "[outa]",
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "256k",
            "-ar", "48000",
            "-t", f"{duration:.3f}",
            "-movflags", "+faststart",
            str(out_path),
        ]
    else:
        cmd += [
            "-filter_complex", filter_complex,
            "-map", "[outa]",
            "-c:a", "pcm_s24le",
            "-ar", "48000",
            "-t", f"{duration:.3f}",
            str(out_path),
        ]

    print(f"Mixing {len(cues)} real SFX cues -> {out_path} ({duration:.2f}s, target {args.target_lufs} LUFS)")
    if args.dry_run:
        print("DRY-RUN COMMAND:")
        print(" ".join(cmd))
        return

    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("FFMPEG ERROR:", res.stderr, file=sys.stderr)
        sys.exit(res.returncode)
    print(f"DONE: {out_path}")


if __name__ == "__main__":
    main()
