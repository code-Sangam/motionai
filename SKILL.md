---
name: motionai
description: Motion graphics editing skill with reference based faceless and presenter-led editing, TinyASR transcription, premium local SFX selection and precise timeline placement. Trigger when the user invokes /motionai, @motionai, motionai, or asks for video editing or motion graphics.
---

# motionai — Professional Motion Graphics AI Skill

Invoke this skill with `/motionai` or `@motionai` when supported, or say `motionai` in agents without slash/at skill syntax. When installed in an agent's supported skills directory, use this `SKILL.md` and relevant supporting files for video editing or motion graphics. A GitHub URL alone does not install a skill; follow `INSTALL.md`.

---

## Mandatory First Step: Inspect the ENTIRE Skill & Reference Videos + Dependencies

Before generating or rendering any video, inspect the skill folders and every reference clip in both `references/faceless-editing-videos/` and `references/faced-reference-videos/`:

```bash
# 1. Verify dependencies (including ffmpeg & ffprobe)
python scripts/setup_env.py

# 2. Inventory ALL skill folders + probe & extract contact sheets from references/faceless-editing-videos/
python scripts/inspect_references.py
```

Read and inspect **every folder** before planning your edit:
- `BG/` (+ `BG/BG-CATALOG.md`) — supplied backgrounds for graphics-led scenes
- `SFX/` (+ `SFX/SFX-INDEX.md`, `SFX/SFX-CATALOG.json`) — organized real sound effects
- `styles/` — all 7 motion graphics engines (`style.json`, `style.md`, `base.js`)
- `fonts/` — all 14 bundled font families & `fonts.css`
- `engine/` — player & HiDPI templates
- `references/` — ALL docs (`story-guide.md`, `example-story-warm-canvas.js`, `premium-saas-motion.md`, `image-pipeline.md`, `font-catalog.md`, `qc-checklist.md`, **`REFERENCE-VIDEO-ANALYSIS.md`**)
- **Both reference folders** — visually inspect the generated contact sheets + metadata for every clip to match pacing, typography contrast, framing, graphic reveals, camera depth, and polish.
- `scripts/` & `workflows/` & `server/` — all helper scripts and tooling

```bash
# Or inspect missing Python packages and install automatically where allowed:
python scripts/setup_env.py --install-python
```

Required toolchain:
- **`ffmpeg` & `ffprobe`** for audio mixing and video inspection. The bundled Python command-line tools do not render a complete motion graphics video; a separate frame renderer is needed to create the silent video first.
  - Windows: `winget install Gyan.FFmpeg`
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install -y ffmpeg`
- **Python 3.10+** with required packages `pillow`, `numpy`, and `requests`. `playwright`/Chromium and `rembg` are optional helpers, not requirements of the current setup checker.

### Current Tool Limits
- `auto-video-editor.py` creates a starter `story.js` scaffold from supplied script text. It does not browse the web or render an MP4.
- `scripts/transcribe_tinyasr.py` runs the installed TinyASR CLI on local audio/video and saves transcript text plus JSON word timing. TinyASR is a separate install and downloads its model on first use.
- `scripts/inspect_references.py` inventories the skill and probes reference videos, then creates contact sheets. It does not interpret the clips; review the sheets and analysis document yourself.
- `scripts/mix_sfx_ffmpeg.py` mixes local SFX and can preserve source-video audio when requested. It expects a rendered video as input; it does not create the video frames.
- Do not report an MP4, transcription, internet research, or QC result unless that work was actually completed with an available tool.

---

## The 10 Strict Non-Negotiable Rules

### 1. Follow the requested workflow
Use the workflow from `INSTRUCTION.txt` and `WORKFLOW.md`, filling details already supplied by the user:
1. Identify **Input**: A) Raw video file, B) Script text, C) Topic keyword; ask only for missing details.
2. Set **Duration** (seconds) & aspect ratio (`16:9`, `9:16`, `1:1`); ask only if needed.
3. Ask **Style**: A) Explainer, B) Complete Motion Graphics, C) Hybrid, D) Auto
4. Set **Tone**: `professional` / `energetic` / `calm` / `fun` (default: `professional`)
5. Load the chosen style from `styles/<style>/` (`style.json`, `style.md`, `base.js`), fonts from `fonts/`, and engine from `engine/`.
6. For raw footage with speech, use TinyASR, review transcript errors, then align captions and edits to its word timestamps. Build `story.js` + `sfx-cues.json`; render at **60 FPS** only when a renderer is available; mix real SFX with **`ffmpeg`**, inspect an actual output, and deliver only files that were created.

### 2. Choose premium SFX from the local `SFX/` library
Before designing sound, query the organized `SFX/` library:
- Read `SFX/SFX-INDEX.md` and query `SFX/SFX-CATALOG.json` using:
  ```bash
  python scripts/query_sfx.py --pro-only --category "Ui Sound Effects" --limit 25
  python scripts/query_sfx.py --pro-only --recommended card-pop
  python scripts/query_sfx.py --pro-only --search "smooth whoosh"
  ```
- Every final edit must use suitable, real SFX from `SFX/`, with `curated-premium` searched first. If that tier has no fitting cue, search `saas-ui`, `pro-motion`, then `cinematic-pro`. Choose by actual preview/listening, verify the selected file exists, and keep the path inside this skill's `SFX/` folder. If none can be auditioned, disclose that before delivery.
- Choose sounds matching the video's topic, mood, pacing, and selected style. A tier label is a curation hint, not a license grant or a substitute for listening.
- Build a cue sheet against the exact timeline before mixing: every cue needs an event label, start time, duration/trim, gain, and fade. Place transient hits on the visual settle/impact frame; lead a whoosh into its cut so its peak crosses the transition; resolve a riser on the reveal. At 60 FPS, align one-shot impacts within one frame. Never add cues to empty beats just to increase the count.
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

### 6. Inspect Skill Folders & Reference Videos
- Run `python scripts/inspect_references.py` to inventory folders, probe every reference clip in both reference folders, and generate contact sheets.
- Visually review those sheets and read `references/REFERENCE-VIDEO-ANALYSIS.md` before planning the edit. The script does not perform visual interpretation by itself.
- Always consult the rest of `references/`:
  - `references/story-guide.md` — `EDIT` contract, pure function of `t`, seeded RNG (`CM.rng`), performance budget.
  - `references/example-story-warm-canvas.js` — complete working reference edit.
  - `references/premium-saas-motion.md` — camera angle & SaaS animation system.
  - `references/image-pipeline.md` — sourcing, watermark rejection, background removal, and staging.
  - `references/font-catalog.md` — typography pairing rules (2–3 bundled families/video, max 2/scene).
  - `references/qc-checklist.md` — mandatory post-render inspection & fix loop.
  - `references/REFERENCE-VIDEO-ANALYSIS.md` — analysis of both faceless and presenter-led reference clips.

### 7. Internet Images: Clear, Non-Watermarked & Background-Removed Before Placing
Follow `references/image-pipeline.md` strictly:
- Fetch real, relevant, high-resolution images/official logos from the internet when they strengthen the video.
- **Strictly reject any watermarked image** (never try to erase watermarks — pick clean official/CC0/royalty-free sources only).
- **Before placing an image in the video, inspect and prepare it.** `scripts/filter_image.py` supports background removal and transparent-margin trimming; it does not reliably remove arbitrary clutter or stray objects. Review the result and clean those manually if needed:
  ```bash
  python scripts/filter_image.py assets/raw/input.jpg assets/clean/output.png --trim --max-size 1200
  ```
- Place cleaned PNGs with **premium SaaS staging** (soft contact shadow, crisp glass frame when appropriate, proportional scaling, 2.5D entrance animation, gentle parallax hold) and log sources in `assets-sources.md`.

### 8. Clean Professional Video — NO Generated Voiceover & Use `BG/` for Graphics-Led Scenes
- **NO voiceover / NO TTS** generated in script, topic, or motion-graphics mode. Output is clean visuals + real `SFX/` mix only. (Only preserve original speech when the user supplies a raw talking-head video.)
- For graphics-led scenes, choose a background image from `BG/` (read `BG/BG-CATALOG.md`) and scale/crop it **without stretching**. For supplied raw footage, preserve the footage as the visual background where appropriate.

### 9. Load this installed skill under the name `motionai`
- Skill name: **`motionai`**
- Whenever the user writes **`motionai`** or requests video editing/motion graphics, follow this skill and read the supporting files relevant to the task. Inspect both reference groups and their analysis before style planning. Installation must be done through the agent's skill loader or the documented installer; the skill cannot install itself merely because a GitHub URL was shared.

### 10. High Frame Rate (60 FPS) + Post-Render Inspection & Improvement Loop
- **Render at `60 FPS`** (`-r 60`, smooth sub-pixel motion every 16.67 ms) so the result feels genuinely animated and liquid-smooth, never choppy/cheap.
- Use a renderer to encode frames; use **`ffmpeg`** for real SFX mixing, loudness normalization, and post-render inspection. Do not claim it encoded the frames unless the actual render command did so.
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
├── references/                 # Story, SaaS motion, camera, image, font, QC guides & video references
├── scripts/                    # Includes TinyASR transcription, reference inspection, SFX, image, and QC helpers
├── workflows/                  # Pipeline workflow scripts
├── server/                     # Local preview dashboard assets
├── auto-video-editor.py        # Pipeline CLI
├── cli.py                      # Quick CLI helper
├── server.py                   # Local preview server
├── check_skill.py              # Full health & integrity validator
└── README.md                   # GitHub documentation
```
