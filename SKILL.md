---
name: motionai
description: Professional, high-FPS (60 FPS) SaaS-grade motion graphics AI video studio using the complete bundled workflow, 7 style engines, 14 font families, BG backgrounds, internet-sourced background-removed images/logos, organized real SFX library mixed via ffmpeg, and mandatory post-render QC loop. Trigger whenever the user invokes "motionai" or asks to create professional motion graphics.
---

# motionai — Professional Motion Graphics AI Skill

**CRITICAL INSTRUCTION FOR ANY AI:**
When this skill folder is pasted or attached into your environment, **register/save this skill under the exact name `motionai`**. Whenever the user calls **`motionai`**, you MUST load ALL resources, rules, scripts, references, fonts, backgrounds (`BG/`), styles (`styles/`), and organized sound effects (`SFX/`) from this folder and strictly follow all rules below — so the user never has to repeat these instructions.

---

## Mandatory First Step: Inspect the ENTIRE Skill & Reference Videos + Dependencies

Before generating or rendering any video, you **MUST** inspect **ALL folders in the entire skill** — NOT just a single folder or file — AND inspect **every reference video** inside `references/Referances_video/`:

```bash
# 1. Verify dependencies (including ffmpeg & ffprobe)
python scripts/setup_env.py

# 2. Inventory ALL skill folders + probe & extract contact sheets from references/Referances_video/
python scripts/inspect_references.py
```

Read and inspect **every folder** before planning your edit:
- `BG/` (+ `BG/BG-CATALOG.md`) — mandatory background images
- `SFX/` (+ `SFX/SFX-INDEX.md`, `SFX/SFX-CATALOG.json`) — organized real sound effects
- `styles/` — all 7 motion graphics engines (`style.json`, `style.md`, `base.js`)
- `fonts/` — all 14 bundled font families & `fonts.css`
- `engine/` — player & HiDPI templates
- `references/` — ALL docs (`story-guide.md`, `example-story-warm-canvas.js`, `premium-saas-motion.md`, `image-pipeline.md`, `font-catalog.md`, `qc-checklist.md`, **`REFERENCE-VIDEO-ANALYSIS.md`**)
- **`references/Referances_video/`** — visually inspect the generated contact sheets + metadata for EVERY reference video to match its pacing, typography contrast, cutout framing, chart reveals, camera depth, and polish (while upgrading to 60 FPS + full 1080p + real `SFX/`!)
- `scripts/` & `workflows/` & `server/` — all helper scripts and tooling

```bash
# Or inspect missing Python packages and install automatically where allowed:
python scripts/setup_env.py --install-python
```

Required toolchain:
- **`ffmpeg` & `ffprobe`** (MUST be installed and used for motion graphics frame encoding, `BG/` compositing, audio SFX mixing, loudness normalization to `-14 LUFS`, and post-render QC!)
  - Windows: `winget install Gyan.FFmpeg`
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install -y ffmpeg`
- **Python 3.10+** with packages: `pillow`, `numpy`, `requests`, `playwright` (+ `python -m playwright install chromium`), and `rembg` (for clean AI background removal on downloaded images/logos).

---

## The 10 Strict Non-Negotiable Rules

### 1. Do NOT Change the Current Workflow
Keep the exact interactive workflow from `INSTRUCTION.txt` and `WORKFLOW.md`:
1. Ask **Input**: A) Raw video file, B) Script text, C) Topic keyword
2. Ask **Duration** (seconds) & aspect ratio (`16:9`, `9:16`, `1:1`)
3. Ask **Style**: A) Explainer, B) Complete Motion Graphics, C) Hybrid, D) Auto
4. Ask **Tone**: `professional` / `energetic` / `calm` / `fun` (default: `professional`)
5. Load the chosen style from `styles/<style>/` (`style.json`, `style.md`, `base.js`), fonts from `fonts/`, and engine from `engine/`.
6. Build `story.js` + `sfx-cues.json`, render at **60 FPS**, mix real SFX with **`ffmpeg`**, inspect output, fix issues, and deliver `final.mp4` + `contact.png`.

### 2. Inspect ALL SFX from `SFX/` Before Choosing
Before designing sound, **always inspect the organized `SFX/` library**:
- Read `SFX/SFX-INDEX.md` and query `SFX/SFX-CATALOG.json` using:
  ```bash
  python scripts/query_sfx.py --pro-only --category "Ui Sound Effects" --limit 25
  python scripts/query_sfx.py --pro-only --recommended card-pop
  python scripts/query_sfx.py --pro-only --search "smooth whoosh"
  ```
- Choose sounds specifically matching the video's topic, mood, pacing, and selected style.
- Prefer `curated-premium` and `saas-ui` / `pro-motion` / `cinematic-pro` tiers first.
- **NEVER** use sounds from `SFX/Anime & Memes/` for professional, SaaS, tech, business, or explainer videos.

### 3. Premium Real SFX from `SFX/` ONLY — Never Generate SFX
- Every prominent sound effect in the final video **MUST come from real audio files inside `SFX/`**.
- **DO NOT** synthesize/generate primary SFX using `k.play()` oscillators or fake generated beeps. (Legacy `k.play()` calls in style `base.js` demos are procedural placeholders — keep `base.js` intact, leave `score(k)` silent/empty for real-SFX renders, and mix the actual local recordings via `ffmpeg`!)
- Mix all selected real SFX files into the final video using **`scripts/mix_sfx_ffmpeg.py`**:
  ```bash
  python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --duration 30 --video raw_video.mp4 --out final.mp4
  ```

### 4. No Unnecessary SFX & Exact Timeline Placement
- Every single SFX must justify its presence by anchoring a **real visual event** on the shared `TL` / `CUTS` timeline:
  - Clicks land on the exact frame the cursor presses or UI responds.
  - Pops land as a card, chip, or badge settles into place.
  - Whooshes span the transition window (peaking right at the cut midpoint).
  - Risers resolve exactly at the hook impact or reveal frame.
- **NO spam**: keep max **2 prominent SFX at once**, leave intentional quiet breathing space between beats, trim long tails, apply smooth fade-in/fade-out (`5–15 ms` micro-fades to avoid clicks), and normalize output to **`-14 LUFS`** (`TP <= -1.0 dBTP`).

### 5. Premium SaaS-Like Animations with Camera Angles (No Boring/Cheap Edits)
Follow `references/premium-saas-motion.md` strictly:
- Use cinematic camera choreography: **slow dolly push-ins**, **zoom-through morphs**, **directional whip-pans with motion blur**, **2.5D perspective tilts (`drawYaw` / isometric cards)**, **multi-layer parallax**, and **tracked focus zooms**.
- Use silky SaaS easing (`easeSaaS`, `easeOutQuint`, `easeInOutQuart`, damped `easeSpring`) — **NO linear slides, NO cheap PowerPoint fades, NO tacky bounces, NO static dead frames**.
- Use masked text reveals, staggered cascades (`55–95 ms`), crisp `1px` rim borders, layered soft shadows, and subtle anti-banding grain.

### 6. Inspect ALL Skill Folders & Reference Videos (`references/Referances_video/`)
- **NEVER rely on only a single folder or file.** Always run `python scripts/inspect_references.py` and load ALL folders (`BG/`, `SFX/`, `styles/`, `fonts/`, `engine/`, `references/`, `references/Referances_video/`, `scripts/`, `workflows/`, `server/`).
- Always visually inspect every video inside `references/Referances_video/` (and read `references/REFERENCE-VIDEO-ANALYSIS.md`) to study pacing, typography contrast, cutout framing, chart animations, bounding-box tags, and depth/parallax before designing your video.
- Always consult the rest of `references/`:
  - `references/story-guide.md` — `EDIT` contract, pure function of `t`, seeded RNG (`CM.rng`), performance budget.
  - `references/example-story-warm-canvas.js` — complete working reference edit.
  - `references/premium-saas-motion.md` — camera angle & SaaS animation system.
  - `references/image-pipeline.md` — sourcing, watermark rejection, background removal, and staging.
  - `references/font-catalog.md` — typography pairing rules (2–3 bundled families/video, max 2/scene).
  - `references/qc-checklist.md` — mandatory post-render inspection & fix loop.
  - `references/REFERENCE-VIDEO-ANALYSIS.md` — inspected DNA of `references/Referances_video/`.

### 7. Internet Images: Clear, Non-Watermarked & Background-Removed Before Placing
Follow `references/image-pipeline.md` strictly:
- Fetch real, relevant, high-resolution images/official logos from the internet when they strengthen the video.
- **Strictly reject any watermarked image** (never try to erase watermarks — pick clean official/CC0/royalty-free sources only).
- **Before placing ANY image in the video, filter it** (remove background + remove clutter/stray objects + trim empty margins + anti-alias edges) using:
  ```bash
  python scripts/filter_image.py assets/raw/input.jpg assets/clean/output.png --trim --max-size 1200
  ```
- Place cleaned PNGs with **premium SaaS staging** (soft contact shadow, crisp glass frame when appropriate, proportional scaling, 2.5D entrance animation, gentle parallax hold) and log sources in `assets-sources.md`.

### 8. Clean Professional Video — NO Voiceover & MUST Use `BG/` Backgrounds
- **NO voiceover / NO TTS** generated in script, topic, or motion-graphics mode. Output is clean visuals + real `SFX/` mix only. (Only preserve original speech when the user supplies a raw talking-head video.)
- **MUST use a background image from `BG/`** (read `BG/BG-CATALOG.md` to pick the best match for your style and light/dark contrast). Scale/crop/rotate cleanly via `ffmpeg` or Canvas **without stretching** — never default to a lazy solid black or white rectangle.

### 9. Register & Load Everything Under Skill Name `motionai`
- Skill name: **`motionai`**
- Whenever the user writes **`motionai`** (e.g. `motionai make a 30s SaaS launch video about X`), automatically load this entire skill folder (`SKILL.md`, `INSTRUCTION.txt`, `WORKFLOW.md`, `PRODUCTION-QUALITY.md`, `BG/BG-CATALOG.md`, `SFX/SFX-INDEX.md`, `SFX/SFX-CATALOG.json`, `styles/`, `fonts/`, `engine/`, `references/`, `scripts/`) and execute every rule without asking the user to re-explain them.

### 10. High Frame Rate (60 FPS) + Mandatory Post-Render Inspection & Improvement Loop
- **Render at `60 FPS`** (`-r 60`, smooth sub-pixel motion every 16.67 ms) so the result feels genuinely animated and liquid-smooth, never choppy/cheap.
- **Always use `ffmpeg`** for frame encoding, background compositing, real SFX mixing, loudness normalization, and subtle anti-banding polish (`-crf 16 -preset slow -pix_fmt yuv420p -movflags +faststart`).
- **After finishing the video, MUST run QC inspection**:
  ```bash
  python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
  ```
- Visually inspect `qc_report/inspect_contact.png` and review `qc_report/inspect_summary.json` against `references/qc-checklist.md`.
- **If ANY error, cheap animation, bad crop, background halo, frame drop, clipping, or misplaced/weak SFX exists — FIX it and re-render until spotless.**

---

## Quick File Map

```
motionai (skill root)/
├── SKILL.md                    # Master motionai skill definition (load first)
├── INSTRUCTION.txt             # Interactive question flow & quick-paste prompt
├── WORKFLOW.md                 # End-to-end automated pipeline
├── PRODUCTION-QUALITY.md       # Professional production standards
├── AUDIO-POLICY.md             # No-voiceover + real SFX/ffmpeg policy
├── SFX-MAPPING.md              # Visual event -> real SFX/ category & file guide
├── STYLES.md                   # 7-style selection guide
├── skill.json                  # Machine-readable config (motionai v2.0)
├── BG/                         # Mandatory video backgrounds + BG-CATALOG.md
├── SFX/                        # Organized real SFX library + SFX-CATALOG.json + SFX-INDEX.md
├── styles/                     # 7 motion graphics engines (base.js, style.json, style.md)
├── fonts/                      # 14 bundled font families (ttf, web, fonts.css)
├── engine/                     # Player & HiDPI templates
├── references/                 # Story, SaaS motion, camera, image, font & QC guides
├── scripts/                    # setup_env.py, inspect_references.py, query_sfx.py, mix_sfx_ffmpeg.py, filter_image.py, inspect_video.py
├── workflows/                  # Pipeline workflow scripts
├── server/                     # Local preview dashboard assets
├── auto-video-editor.py        # Pipeline CLI
├── cli.py                      # Quick CLI helper
├── server.py                   # Local preview server
├── check_skill.py              # Full health & integrity validator
└── README.md                   # GitHub documentation
```
