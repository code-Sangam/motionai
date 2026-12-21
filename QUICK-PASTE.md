# Quick Paste — `motionai` Skill

## Paste This Into Any AI Environment

````markdown
Register this skill folder as **`motionai`**. Whenever I say **`motionai`**, load ALL files in this folder (`SKILL.md`, `INSTRUCTION.txt`, `WORKFLOW.md`, `PRODUCTION-QUALITY.md`, `BG/`, `SFX/`, `styles/`, `fonts/`, `engine/`, `references/`, `scripts/`) and follow all 10 strict rules:

1. Keep the existing workflow unchanged: ask Input -> Duration & Aspect -> Style -> Tone -> build -> render -> inspect -> improve -> deliver.
2. Check/install dependencies first (`python scripts/setup_env.py`), including **`ffmpeg` & `ffprobe`**, and use `ffmpeg` for compositing, 60 FPS encoding, SFX mixing, and QC.
3. Inspect `SFX/SFX-INDEX.md` and `SFX/SFX-CATALOG.json` (`python scripts/query_sfx.py --pro-only`) BEFORE picking sound effects.
4. Use **real audio files from `SFX/` ONLY** mixed with `ffmpeg` (`scripts/mix_sfx_ffmpeg.py`) — NEVER synthesize primary SFX with `k.play()`.
5. No unnecessary SFX and no wrong timing: sync to `TL`/`CUTS`, max 2 simultaneous, trim/fade cleanly, `-14 LUFS`, avoid `SFX/Anime & Memes/` in pro videos.
6. Build **premium SaaS-like animations with camera angles** (dolly, zoom-through, whip-pan, 2.5D tilt, parallax, SaaS easing, masked reveals — `references/premium-saas-motion.md`).
7. **Inspect the ENTIRE skill (ALL folders — never just one)** plus every reference video in `references/Referances_video/` using `python scripts/inspect_references.py`, and read `references/REFERENCE-VIDEO-ANALYSIS.md` along with the rest of `references/` before planning the edit.
8. Fetch clear, **non-watermarked** internet images/logos, **remove backgrounds & clutter first** (`scripts/filter_image.py`), stage cleanly, and log `assets-sources.md`.
9. Clean, professional video with **NO voiceover** (for script/topic mode) and **MUST use a background from `BG/`** (`BG/BG-CATALOG.md`).
10. Render at **60 FPS** and run `python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report` — inspect `inspect_contact.png`, fix ANY cheap edit/bug/halo/misplaced SFX, and re-render before delivering.
````

## Core Commands

```bash
python scripts/setup_env.py
python scripts/query_sfx.py --pro-only --categories
python scripts/filter_image.py assets/raw/item.jpg assets/clean/item.png --trim --max-size 1200
python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --video silent_60fps.mp4 --out final.mp4
python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
python check_skill.py --all
```

## Available Styles

| Style | Use For | Recommended `BG/` |
|-------|---------|-------------------|
| `creator-motion-graphics` | Business, punchy kinetic type | `BG/Background_Image_3.jpg` |
| `clean-tech` | SaaS launches, UI cards | `BG/Background_Image_1.jpg` / `4.jpg` |
| `software-walkthrough` | App demos, cursor tutorials | `BG/Background_Image_2.jpg` / `4.jpg` |
| `data-story` | Data, KPI counters, charts | `BG/Background_Image_3.jpg` / `4.jpg` |
| `warm-canvas` | Editorial, talking head explainer | `BG/Background_Image_2.jpg` |
| `chalk-talk` | Educational hand-drawn | Chalkboard style |
| `pop-info` | Playful flat vector infographic | `BG/Background_Image_1.jpg` |

See `SKILL.md` for full rules and `README.md` for repository setup.
