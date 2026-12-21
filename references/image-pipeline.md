# Internet Image & Logo Pipeline (Clean, Non-Watermarked, Filtered)

Whenever a video benefits from real product photos, official logos, icons, screenshots, or visual cutouts, follow this strict pipeline. **Never place raw unedited backgrounds, ugly white boxes, or watermarked stock images directly into a video.**

## 1. Sourcing Rules (Internet Search)

1. Search the web for **high-resolution, clean, non-watermarked** visuals matching the exact topic:
   - Official brand/press kits, Wikimedia Commons, Simple Icons, official docs/product pages for logos and UI screenshots.
   - Public-domain / CC0 / clean royalty-free photography (Unsplash, Pexels, Pixabay, official press kits) for photos.
2. **Strictly reject**:
   - Any image with watermarks (`Shutterstock`, `Getty`, `iStock`, `Adobe Stock`, `Vecteezy`, `Dreamstime`, `Alamy`, diagonal watermarks, corner stamps).
   - Low-resolution thumbnails (< 512 px for hero objects/logos) or blurry JPEG artifacts.
   - AI-slop distorted logos or fake invented brand marks.
   - **Never** attempt to erase/remove a watermark — skip the image and find a legitimately clean source instead.
3. Save all downloaded assets inside the video project folder (`assets/raw/`) and record source URL, license/usage note, and scene/timestamp in `assets-sources.md`.

## 2. Mandatory Pre-Placement Filtering (Background & Clutter Removal)

Before placing ANY fetched image or logo into the video, **clean and filter it**:

1. **Remove solid/cluttered background** so the object/logo floats cleanly over the `BG/` image and SaaS cards (transparent PNG with crisp alpha edge — no ugly white rectangle!).
2. **Remove unnecessary objects/distractions**: crop tightly to the subject (`alpha bbox trim`), clean stray edge halos/fringing, ensure neutral color grading so it harmonizes with the scene's `BG/`.
3. **Run the bundled helper script**:
   ```bash
   # Auto-remove background (uses rembg if installed, falls back to smart solid-color chroma/edge removal) + trim + soft anti-aliased edge
   python scripts/filter_image.py assets/raw/product.jpg assets/clean/product.png --trim --max-size 1200

   # Force clean white/black background knockout for logos/icons
   python scripts/filter_image.py assets/raw/logo.png assets/clean/logo.png --mode bg-color --tolerance 28 --trim --pad 16
   ```
4. **Visually inspect** every cleaned PNG in `assets/clean/` before rendering the final video:
   - Check edges are smooth (no jagged white/black halo).
   - Check nothing important from the logo/subject got erased.
   - Check transparency works on both light and dark `BG/` surfaces.

## 3. Premium Placement & Animation in Video

Never slap a filtered image flat in the middle of the screen! Present every image/logo with SaaS-level staging:

- **Frame it with intent**: either floating with a realistic soft contact shadow + subtle rim glow, **or** nested inside a glass/elevated card (`1px` crisp border, rounded corners `20–28px`, subtle inner reflection).
- **Animate it smoothly at 60 FPS**:
  - Entrance: scale `0.86 → 1.00` + subtle vertical rise (`28px → 0`) + slight 2.5D yaw tilt (`8° → 0°`) using `easeSaaS` or `easeSpring`.
  - Hold: ultra-subtle floating drift (`±4px` vertical sine, `±1.2°` tilt) or slow parallax relative to `BG/`.
  - Exit: masked slide or camera zoom-through into the next scene.
- **Sync with a clean local SFX**: e.g., a subtle `Pop/Premium And Smooth Pop.wav` or `Ui Sound Effects/UI Premium Open.wav` right as the object settles (never overdo it).
- **Maintain aspect ratio**: always scale proportionally (`Math.min(boxW / img.width, boxH / img.height)`). Never distort or stretch.
