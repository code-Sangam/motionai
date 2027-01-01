#!/usr/bin/env python3
"""
FILTER IMAGE
filter_image.py — Clean and prepare downloaded images/logos before placing in video.

Removes solid or photo backgrounds, trims empty margins, optionally adds clean padding,
feathers jagged edges slightly, and resizes proportionally without distortion.

Usage:
    python scripts/filter_image.py raw/product.jpg clean/product.png --trim --max-size 1200
    python scripts/filter_image.py raw/logo.png clean/logo.png --mode bg-color --tolerance 32 --trim --pad 16
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageFilter
    import numpy as np
except ImportError:
    print("ERROR: pillow and numpy are required. Run: python scripts/setup_env.py --install-python", file=sys.stderr)
    sys.exit(1)


def remove_bg_rembg(img: Image.Image) -> Image.Image:
    from rembg import remove  # type: ignore
    return remove(img.convert("RGBA"))


def remove_bg_corner_flood(img: Image.Image, tolerance: int = 30) -> Image.Image:
    """Smart edge-connected background removal using corner color sampling (great for logos/product shots)."""
    rgba = img.convert("RGBA")
    arr = np.array(rgba, dtype=np.int16)
    h, w, _ = arr.shape

    # Sample the 4 corners
    corners = [arr[0, 0, :3], arr[0, w - 1, :3], arr[h - 1, 0, :3], arr[h - 1, w - 1, :3]]
    # Pick median corner RGB as dominant background color
    bg = np.median(np.array(corners), axis=0)

    diff = np.sqrt(np.sum((arr[:, :, :3] - bg) ** 2, axis=2))
    is_bg = diff <= tolerance

    # BFS flood fill from all border pixels so interior white/black parts of a logo are preserved!
    visited = np.zeros((h, w), dtype=bool)
    stack = []
    for x in range(w):
        if is_bg[0, x]:
            stack.append((0, x))
        if is_bg[h - 1, x]:
            stack.append((h - 1, x))
    for y in range(h):
        if is_bg[y, 0]:
            stack.append((y, 0))
        if is_bg[y, w - 1]:
            stack.append((y, w - 1))

    while stack:
        cy, cx = stack.pop()
        if visited[cy, cx]:
            continue
        visited[cy, cx] = True
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_bg[ny, nx]:
                stack.append((ny, nx))

    alpha = arr[:, :, 3].copy()
    alpha[visited] = 0

    # Soft feather on immediate boundary pixels to reduce halos
    edge_soft = (diff > tolerance) & (diff <= tolerance + 18)
    # Apply slight alpha softening only near cleared border pixels
    mask_img = Image.fromarray(alpha.astype(np.uint8), mode="L")
    blurred = np.array(mask_img.filter(ImageFilter.GaussianBlur(radius=0.8)), dtype=np.uint8)
    alpha_out = np.where(visited, 0, np.where(edge_soft, np.minimum(alpha, blurred), alpha)).astype(np.uint8)

    out = rgba.copy()
    out.putalpha(Image.fromarray(alpha_out, mode="L"))
    return out


def trim_and_pad(img: Image.Image, pad: int = 0) -> Image.Image:
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    if pad > 0:
        canvas = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
        canvas.paste(img, (pad, pad), img)
        return canvas
    return img


def resize_max(img: Image.Image, max_size: int) -> Image.Image:
    w, h = img.size
    longest = max(w, h)
    if longest <= max_size:
        return img
    scale = max_size / longest
    new_size = (max(1, int(round(w * scale))), max(1, int(round(h * scale))))
    return img.resize(new_size, Image.Resampling.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description="Remove background & prepare clean PNG assets for motionai")
    parser.add_argument("input", help="Input image path")
    parser.add_argument("output", help="Output PNG path")
    parser.add_argument("--mode", choices=["auto", "rembg", "bg-color", "none"], default="auto")
    parser.add_argument("--tolerance", type=int, default=30, help="Color distance for bg-color removal (default: 30)")
    parser.add_argument("--trim", action="store_true", help="Trim transparent empty borders")
    parser.add_argument("--pad", type=int, default=8, help="Transparent padding after trim (default: 8)")
    parser.add_argument("--max-size", type=int, default=1400, help="Max width/height in pixels (default: 1400)")
    args = parser.parse_args()

    src = Path(args.input)
    dst = Path(args.output)
    if not src.exists():
        print(f"ERROR: Input not found: {src}", file=sys.stderr)
        sys.exit(1)

    img = Image.open(src).convert("RGBA")
    orig_size = img.size
    used_mode = args.mode

    if args.mode in ("auto", "rembg"):
        try:
            img = remove_bg_rembg(img)
            used_mode = "rembg"
        except Exception as e:
            if args.mode == "rembg":
                print(f"ERROR: rembg failed ({e}). Install with: pip install rembg onnxruntime", file=sys.stderr)
                sys.exit(1)
            print(f"  [info] rembg unavailable ({e}); falling back to smart edge flood-fill bg removal.")
            img = remove_bg_corner_flood(img, tolerance=args.tolerance)
            used_mode = "bg-color"
    elif args.mode == "bg-color":
        img = remove_bg_corner_flood(img, tolerance=args.tolerance)

    if args.trim:
        img = trim_and_pad(img, pad=args.pad)
    if args.max_size:
        img = resize_max(img, args.max_size)

    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst, format="PNG")
    print(f"DONE ({used_mode}): {orig_size[0]}x{orig_size[1]} -> {img.size[0]}x{img.size[1]} saved to {dst}")


if __name__ == "__main__":
    main()
