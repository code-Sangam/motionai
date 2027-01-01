#!/usr/bin/env python3
"""
setup_env.py — Check (and optionally install) all motionai dependencies.

Usage:
    python scripts/setup_env.py
    python scripts/setup_env.py --install-python
"""

import argparse
import importlib.util
import platform
import shutil
import subprocess
import sys

REQUIRED_PYTHON = [
    ("PIL", "pillow"),
    ("numpy", "numpy"),
    ("requests", "requests"),
]

OPTIONAL_PYTHON = [
    ("playwright", "playwright"),
    ("rembg", "rembg"),
    ("onnxruntime", "onnxruntime"),
]


def has_module(mod_name: str) -> bool:
    return importlib.util.find_spec(mod_name) is not None


def check_cmd(cmd: str) -> str | None:
    return shutil.which(cmd)


def ffmpeg_install_hint() -> str:
    sys_name = platform.system().lower()
    if "windows" in sys_name:
        return "winget install Gyan.FFmpeg"
    if "darwin" in sys_name:
        return "brew install ffmpeg"
    return "sudo apt update && sudo apt install -y ffmpeg"


def main():
    parser = argparse.ArgumentParser(description="Check & install motionai environment dependencies")
    parser.add_argument("--install-python", action="store_true", help="Install missing Python packages via pip")
    parser.add_argument("--install-chromium", action="store_true", help="Run `playwright install chromium`")
    args = parser.parse_args()

    print("=" * 60)
    print("motionai — ENVIRONMENT & DEPENDENCY CHECK")
    print("=" * 60)
    print(f"Python: {sys.version.split()[0]} ({sys.executable})")
    print(f"OS:     {platform.system()} {platform.release()}\n")

    missing_sys = []
    for tool in ("ffmpeg", "ffprobe"):
        path = check_cmd(tool)
        if path:
            try:
                ver = subprocess.check_output([tool, "-version"], text=True, timeout=10).splitlines()[0]
            except Exception:
                ver = "installed"
            print(f"  [OK]   {tool:10s} -> {ver}")
        else:
            print(f"  [MISS] {tool:10s} -> Install: {ffmpeg_install_hint()}")
            missing_sys.append(tool)

    missing_req = []
    print("\nRequired Python packages:")
    for mod, pkg in REQUIRED_PYTHON:
        if has_module(mod):
            print(f"  [OK]   {pkg}")
        else:
            print(f"  [MISS] {pkg}")
            missing_req.append(pkg)

    missing_opt = []
    print("\nRecommended Python packages (rendering & background removal):")
    for mod, pkg in OPTIONAL_PYTHON:
        if has_module(mod):
            print(f"  [OK]   {pkg}")
        else:
            print(f"  [OPT]  {pkg}")
            missing_opt.append(pkg)

    tinyasr = check_cmd("tinyasr")
    if tinyasr:
        print("\n  [OK]   TinyASR CLI (local speech transcription)")
    else:
        print("\n  [OPT]  TinyASR CLI (install with: uv tool install --python 3.12 --no-build tinyasr)")

    if args.install_python:
        to_install = missing_req + missing_opt
        if to_install:
            print(f"\nInstalling Python packages: {', '.join(to_install)}")
            subprocess.check_call([sys.executable, "-m", "pip", "install", *to_install])
            missing_req = [pkg for mod, pkg in REQUIRED_PYTHON if not has_module(mod)]
        else:
            print("\nAll Python packages already installed.")

    if args.install_chromium:
        if has_module("playwright"):
            print("\nInstalling Playwright Chromium browser...")
            subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
        else:
            print("\nInstall playwright first: python scripts/setup_env.py --install-python")

    print("\n" + "=" * 60)
    if missing_sys or missing_req:
        print("STATUS: ACTION NEEDED")
        if missing_sys:
            print(f"  Install system tools: {ffmpeg_install_hint()}")
        if missing_req:
            print("  Install Python deps:  python scripts/setup_env.py --install-python")
        sys.exit(1)
    else:
        print("STATUS: READY (ffmpeg + required Python deps available)")
        if missing_opt:
            print(f"  Tip: For headless rendering & AI bg removal, run:")
            print(f"    python scripts/setup_env.py --install-python --install-chromium")
        sys.exit(0)


if __name__ == "__main__":
    main()
