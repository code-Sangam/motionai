# Professional Video Production Standard (`motionai`)

Use this standard alongside the existing question flow (`Input -> Duration/Aspect -> Style -> Tone -> Build -> Render -> Inspect`) and selected style engine. **Do not replace the style engines or existing workflow.**

## 1. Inspect the ENTIRE Skill, Reference Videos & `ffmpeg` First
- **Never rely on a single folder or file.** Inspect ALL folders (`BG/`, `SFX/`, `styles/`, `fonts/`, `engine/`, `references/`, `references/Referances_video/`, `scripts/`, `workflows/`, `server/`) and every reference video inside `references/Referances_video/` before planning:
  ```bash
  python scripts/setup_env.py
  python scripts/inspect_references.py
  ```
- Read `references/REFERENCE-VIDEO-ANALYSIS.md` and visually inspect the generated contact sheets for every video in `references/Referances_video/`.
- Ensure **`ffmpeg`** and **`ffprobe`** are installed and use them for `BG/` compositing, 60 FPS video encoding, real `SFX/` audio mixing (`scripts/mix_sfx_ffmpeg.py`), loudness normalization (`-14 LUFS`), and QC (`scripts/inspect_video.py`).

## 2. Research & Story
- For topic-only requests, research the subject on the live web using reliable, primary sources. Never present placeholder/sample script data as real facts.
- Build a tight beat sheet with **one shared `TL` / `CUTS` / `SPANS` timeline** driving BOTH animation and `sfx-cues.json`.
- Keep **NO voiceover** by default for script/topic/motion-graphics videos (preserve original voice only when the user supplies raw footage).

## 3. Mandatory `BG/` Background
- Every no-voiceover motion graphics video **MUST** use a background image from `BG/` (catalogued in `BG/BG-CATALOG.md`).
- Rotate/scale/crop cleanly with `ffmpeg` or Canvas — **never stretch** a portrait background into landscape, and never fall back to a lazy flat `#000`/`#fff` rectangle.
- Add subtle ambient drift/parallax and anti-banding film grain (`noise=alls=3:allf=t+u`) so gradients stay silky smooth.

## 4. Internet Images & Logos (Non-Watermarked + Pre-Filtered)
Follow `references/image-pipeline.md`:
- Fetch clear, high-resolution, **non-watermarked** photos, screenshots, or official logos from reliable web sources. Reject any watermarked stock preview — never erase watermarks.
- **Before placing ANY image in the video, filter it** (remove background, remove unnecessary objects/clutter, trim empty borders, soften jagged edges) using `scripts/filter_image.py`.
- Stage every cleaned PNG with **premium SaaS placement**: soft contact shadow, optional glass card frame, proportional aspect ratio, 2.5D entrance, subtle parallax hold.
- Log every external asset URL, license note, and timestamp in `assets-sources.md`.

## 5. Premium SaaS Motion, Camera Angles & 60 FPS
Follow `references/premium-saas-motion.md`:
- Render at **`60 FPS`** by default for fluid, animated motion graphics (no choppy low-FPS slideshows).
- Use real camera choreography: slow dolly push-ins, zoom-through morphs, whip-pans with motion blur, 2.5D perspective card tilts (`drawYaw`), multi-layer parallax, and tracked focus zooms.
- Use SaaS easing (`easeSaaS`, `easeOutQuint`, `easeInOutQuart`, damped `easeSpring`) — **zero linear slides, zero cheap PowerPoint fades, zero static dead frames**.
- Keep typography restrained: **2–3 complementary bundled font families per video, max 2 per scene**, high phone-size readability, consistent caption/UI face.

## 6. Real Sound Effects from `SFX/` ONLY (No Synthesis, No Spam)
- Inspect `SFX/SFX-INDEX.md` and query `SFX/SFX-CATALOG.json` (`python scripts/query_sfx.py --pro-only`) BEFORE picking sounds.
- **MUST use real audio files from `SFX/`** mixed with `ffmpeg` (`scripts/mix_sfx_ffmpeg.py`). Do NOT use `k.play()` oscillators as the primary SFX track.
- **Avoid `SFX/Anime & Memes/`** in professional/SaaS/business/tech videos.
- Sync every transient to the exact visual event (`±1 frame` at 60 FPS), max 2 simultaneous SFX, trim tails, apply short fades, leave quiet space, normalize to **`-14 LUFS`** / **`<= -1.0 dBTP`**.

## 7. Mandatory Post-Render Inspection & Fix Loop
Follow `references/qc-checklist.md`:
- After rendering `final.mp4`, run:
  ```bash
  python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
  ```
- Open and visually inspect `qc_report/inspect_contact.png` plus `qc_report/inspect_summary.json`.
- If ANY bug, spelling error, flat/cheap edit, white halo on a filtered image, bad crop, low FPS, black/frozen frame, loudness issue, clipping, or misplaced/unnecessary SFX appears — **fix the source, re-render at 60 FPS, and re-inspect before delivering**.
- Deliver ONLY files actually created and verified.
