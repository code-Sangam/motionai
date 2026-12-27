<div align="center">

# `motionai`

**60 FPS SaaS-grade motion graphics AI video skill**

[![Version](https://img.shields.io/badge/version-2.0.0-111827?style=flat-square)](skill.json)
[![60 FPS](https://img.shields.io/badge/render-60%20FPS-2563eb?style=flat-square)](#why-choose-motionai)
[![Real SFX](https://img.shields.io/badge/real%20SFX-6%2C061-10b981?style=flat-square)](#why-choose-motionai)
[![FFmpeg](https://img.shields.io/badge/pipeline-FFmpeg-059669?style=flat-square)](#workflow)
[![Styles](https://img.shields.io/badge/styles-7-7c3aed?style=flat-square)](#styles--fonts)
[![Fonts](https://img.shields.io/badge/fonts-14-f59e0b?style=flat-square)](#styles--fonts)

Turn any topic, script, or raw video into **premium motion graphics**, 60 FPS motion graphics powered by inspected reference videos, **6,061 real recorded SFX** (`ffmpeg`), `BG/` surfaces, and automated QC. Register once as **`motionai`** and invoke it with one word.

</div>

## Why Choose `motionai`?

- **Reference Video Inspection:** Analyzes real videos in `references/Referances_video/` (`17.89s` SaaS reel documented in [`REFERENCE-VIDEO-ANALYSIS.md`](references/REFERENCE-VIDEO-ANALYSIS.md)) with `4×4` contact sheets instead of blind guessing.
- **6,061 Real SFX — NOT Generated:** Deduplicated real audio recordings (`1,859.3 MB`, 20 categories, 480 duplicates removed / `196.0 MB` saved, `75` `curated-premium` originals) indexed in [`SFX-CATALOG.json`](SFX/SFX-CATALOG.json) & [`SFX-INDEX.md`](SFX/SFX-INDEX.md). Mixed via `ffmpeg` — zero cheap `k.play()` beeps; `SFX/Anime & Memes/` is isolated and blocked in pro edits.
- **Full-Skill Inspection:** Always loads **all 9 folders** (`BG/`, `SFX/`, `styles/`, `fonts/`, `engine/`, `references/`, `scripts/`, `workflows/`, `server/`), never just one file.
- **60 FPS SaaS Camera Motion:** Dolly push-ins, whip-pans, zoom-through morphs, 2.5D tilts, parallax & masked reveals ([`premium-saas-motion.md`](references/premium-saas-motion.md)).
- **Mandatory `BG/` Backgrounds:** 4 clean surfaces ([`BG-CATALOG.md`](BG/BG-CATALOG.md)) scaled/rotated/cropped cleanly via `ffmpeg` — never stretched or flat black/white.
- **Clean Non-Watermarked Images:** Rejects watermarks, removes backgrounds before placement, and logs provenance in `assets-sources.md`.
- **No Voiceover & QC Loop:** Clean sound-effect-only output (preserves original audio only for supplied raw video), verified for FPS, `-14 LUFS`, `<= -1.0 dBTP`, black/frozen frames, cues, and contact sheet (`inspect_contact.png`).

| Feature | Generic AI Prompt | `motionai` v2.0 |
|---------|-------------------|-----------------|
| References | Blind text guesses | Real `references/Referances_video/` contact sheets |
| Sound effects | Synthesized beeps | **6,061 real SFX**, `ffmpeg` mix, memes blocked |
| Context | Single file/prompt | **All 9 skill folders** inspected first |
| Motion & BG | 24–30 fps flat slides | **60 FPS** SaaS camera moves + `BG/` |
| Images | Watermarks / white boxes | Clean sourcing + background removal |
| QC | Ships unchecked | Post-render inspection + fix loop |

## Workflow

```mermaid
flowchart LR
    A["'motionai'"] --> B["Inspect All Folders & Ref Videos"]
    B --> C["Questions (Input, Time, Style, Tone)"]
    C --> D["Query SFX & Filter Images"]
    D --> E["60 FPS Render + BG/"]
    E --> F["FFmpeg Real SFX Mix (-14 LUFS)"]
    F --> G["QC Inspect & Fix"]
    G --> H["Final MP4"]
```

## Quick Start

**1. Clone this repository into a folder named `skill`:**

```bash
git clone https://github.com/code-Sangam/aivideo-editing-skill.git skill
```

**2. Give/attach the `skill` folder to your AI coding agent** (or paste [`PASTE-THIS-ONLY.txt`](PASTE-THIS-ONLY.txt) / [`INSTRUCTION.txt`](INSTRUCTION.txt)) and invoke **`motionai`**:

```text
motionai create a 30s 60 FPS SaaS launch video about <your topic>
```

> Your AI agent will automatically inspect the entire `skill` folder and install/setup all required dependencies (`ffmpeg`, Python packages, Chromium, etc.) in its environment before rendering.

## Styles & Fonts

- **7 Style Engines ([`STYLES.md`](STYLES.md)):** `creator-motion-graphics` (`Background_Image_3.jpg`), `clean-tech` (`1`/`4`), `software-walkthrough` (`2`/`4`), `data-story` (`3`/`4`), `warm-canvas` (`2`), `chalk-talk` (slate), `pop-info` (`1`).
- **14 Bundled Font Families ([`font-catalog.md`](references/font-catalog.md)):** `Anton`, `Archivo`, `Cabin Sketch`, `DM Mono`, `DM Sans`, `Fraunces`, `Fredoka`, `IBM Plex Mono`, `Instrument Serif`, `Inter`, `Inter Tight`, `JetBrains Mono`, `Kalam`, `Noto Sans Devanagari`.
- **Skill Folders (no `logo/`):** `BG/` (4 images), `SFX/` (6,061 audio files, 20 folders), `styles/` (7), `fonts/` (14), `engine/`, `references/`, `scripts/`, `workflows/`, `server/`, plus [`SKILL.md`](SKILL.md), [`skill.json`](skill.json), `check_skill.py`.

---

**License:** Verify third-party licenses for SFX, fonts, reference videos, and sourced images before commercial distribution.
