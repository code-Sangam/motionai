#!/usr/bin/env python3
"""Transcribe local media with the TinyASR CLI and save JSON plus plain text."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path, help="Local audio or video file")
    parser.add_argument("--out", type=Path, default=Path("transcript"), help="Output base path (default: transcript)")
    parser.add_argument("--model", default="en", help="TinyASR model/language set (default: en)")
    parser.add_argument("--language", action="append", help="Known language code; may be repeated")
    args = parser.parse_args()

    media = args.media.resolve()
    if not media.is_file():
        parser.error(f"media file not found: {media}")
    cli = shutil.which("tinyasr")
    if not cli:
        print("TinyASR CLI is missing. Install it with: uv tool install --python 3.12 --no-build tinyasr", file=sys.stderr)
        return 2

    command = [cli, "transcribe", str(media), "--model", args.model, "--json"]
    for language in args.language or []:
        command.extend(["--language", language])
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode:
        print(result.stderr.strip() or f"TinyASR exited with status {result.returncode}", file=sys.stderr)
        return result.returncode
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        print(f"TinyASR did not return valid JSON: {exc}", file=sys.stderr)
        return 3

    args.out.parent.mkdir(parents=True, exist_ok=True)
    json_path = args.out.with_suffix(".json")
    text_path = args.out.with_suffix(".txt")
    json_path.write_text(json.dumps({"engine": "TinyASR", "source": str(media), "result": payload}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    transcript = payload.get("text", "") if isinstance(payload, dict) else ""
    if not transcript and isinstance(payload, dict):
        words = [word.get("text", "") for word in payload.get("words", []) if isinstance(word, dict)]
        transcript = " ".join(words).strip()
    text_path.write_text(transcript + ("\n" if transcript else ""), encoding="utf-8")
    print(f"Transcript JSON: {json_path.resolve()}")
    print(f"Transcript text: {text_path.resolve()}")
    print(f"Words/timing retained in JSON: {json_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
