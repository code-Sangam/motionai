#!/usr/bin/env python3
"""
inspect_references.py — Inventory the motionai skill and probe reference videos.

Generates contact sheets and metadata JSON for videos in both reference folders.
The output supports manual visual review; it does not classify or interpret clips.

Usage:
    python scripts/inspect_references.py
    python scripts/inspect_references.py --out ref_inspection
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
REF_VIDEO_DIRS = [
    SKILL_ROOT / "references" / "faceless-editing-videos",
    SKILL_ROOT / "references" / "faced-reference-videos",
]
VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}


def inventory_skill() -> dict:
    """Summarize EVERY top-level folder and key file inside the skill."""
    summary = {"folders": {}, "root_files": []}
    for entry in sorted(SKILL_ROOT.iterdir()):
        if entry.name == ".git":
            continue
        if entry.is_dir():
            file_count = sum(1 for _ in entry.rglob("*") if _.is_file())
            subfolders = sorted(d.name for d in entry.iterdir() if d.is_dir())
            summary["folders"][entry.name] = {
                "files": file_count,
                "subfolders": subfolders,
            }
        else:
            summary["root_files"].append(entry.name)
    return summary


def probe_video(path: Path) -> dict:
    pr = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True,
    )
    if pr.returncode != 0:
        return {"error": pr.stderr.strip()[:300]}
    info = json.loads(pr.stdout)
    fmt = info.get("format", {})
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    a = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    return {
        "name": path.name,
        "path": str(path.relative_to(SKILL_ROOT)),
        "size_mb": round(path.stat().st_size / (1024 * 1024), 2),
        "duration_sec": round(float(fmt.get("duration", 0)), 2),
        "resolution": f"{v.get('width', '?')}x{v.get('height', '?')}",
        "fps": v.get("avg_frame_rate", "?"),
        "video_codec": v.get("codec_name", "?"),
        "audio": (
            f"{a.get('codec_name')} {a.get('sample_rate')}Hz ch={a.get('channels')}"
            if a else "none"
        ),
    }


def make_contact_sheet(video: Path, duration: float, out_png: Path) -> bool:
    fps = max(0.25, 16.0 / max(duration, 1.0))
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-i", str(video),
        "-vf", f"fps={fps:.4f},scale=360:-2,tile=4x4:padding=6:margin=6",
        "-frames:v", "1", str(out_png),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode == 0 and out_png.exists()


def main():
    parser = argparse.ArgumentParser(description="Inspect entire motionai skill & all reference videos")
    parser.add_argument("--out", default="qc_report/references", help="Output folder for contact sheets & report")
    parser.add_argument("--no-sheets", action="store_true", help="Skip contact sheet generation")
    args = parser.parse_args()

    print("=" * 64)
    print("motionai — FULL SKILL & REFERENCE VIDEO INSPECTION")
    print("=" * 64)

    inv = inventory_skill()
    print("\n[ALL SKILL FOLDERS]")
    for name, meta in inv["folders"].items():
        subs = f" (subfolders: {len(meta['subfolders'])})" if meta["subfolders"] else ""
        print(f"  {name + '/':18s} {meta['files']:5d} file(s){subs}")
    print(f"  Root files:        {len(inv['root_files'])} file(s)")

    out_dir = Path(args.out)
    videos = sorted(
        p for folder in REF_VIDEO_DIRS if folder.exists()
        for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO_EXTS
    )
    folder_names = ", ".join(p.relative_to(SKILL_ROOT).as_posix() for p in REF_VIDEO_DIRS)
    print(f"\n[REFERENCE VIDEOS in {folder_names}: {len(videos)}]")

    has_ffmpeg = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))
    if videos and not has_ffmpeg:
        print("  [WARN] ffmpeg/ffprobe not found — run `python scripts/setup_env.py`")

    results = []
    for i, vp in enumerate(videos, 1):
        if has_ffmpeg:
            meta = probe_video(vp)
            sheet_path = None
            if not args.no_sheets and "error" not in meta:
                out_dir.mkdir(parents=True, exist_ok=True)
                sp = out_dir / f"ref_{i}_contact.png"
                if make_contact_sheet(vp, meta["duration_sec"], sp):
                    sheet_path = str(sp)
            meta["contact_sheet"] = sheet_path
            results.append(meta)
            print(f"  [{i}] {meta.get('name', vp.name)}")
            if "error" in meta:
                print(f"      ERROR: {meta['error']}")
            else:
                print(f"      {meta['duration_sec']}s | {meta['resolution']} | fps={meta['fps']} | audio={meta['audio']} | {meta['size_mb']} MB")
                if sheet_path:
                    print(f"      contact sheet: {sheet_path}")
        else:
            results.append({"name": vp.name, "path": str(vp.relative_to(SKILL_ROOT))})
            print(f"  [{i}] {vp.name}")

    if not args.no_sheets:
        out_dir.mkdir(parents=True, exist_ok=True)
        report_path = out_dir / "skill_and_references_report.json"
        report_path.write_text(
            json.dumps({"inventory": inv, "reference_videos": results}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"\nSaved report: {report_path}")

    analysis_md = SKILL_ROOT / "references" / "REFERENCE-VIDEO-ANALYSIS.md"
    print(f"Reference analysis doc: {'PRESENT' if analysis_md.exists() else 'MISSING'} ({analysis_md})")
    print("=" * 64)


if __name__ == "__main__":
    main()
