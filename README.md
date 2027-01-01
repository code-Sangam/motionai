<div align="center">

# `motionai` — Premium Video Editing & Motion Graphics Skill

**A portable agent skill for polished faceless edits, presenter-led edits, motion graphics, and precisely timed sound design.**

[![Version](https://img.shields.io/badge/version-2.2.0-111827?style=flat-square)](skill.json)
[![60 FPS](https://img.shields.io/badge/render-60%20FPS-2563eb?style=flat-square)](#why-choose-motionai)
[![Real SFX](https://img.shields.io/badge/real%20SFX-6%2C061-10b981?style=flat-square)](#why-choose-motionai)
[![FFmpeg](https://img.shields.io/badge/pipeline-FFmpeg-059669?style=flat-square)](#workflow)
[![Styles](https://img.shields.io/badge/styles-7-7c3aed?style=flat-square)](#styles--fonts)
[![Fonts](https://img.shields.io/badge/fonts-14-f59e0b?style=flat-square)](#styles--fonts)

Use `/motionai` or `@motionai` where the agent supports skill shortcuts. Else invoke it by saying `motionai`. This skill brings together seven visual styles, reference-led editing guidance, TinyASR transcription support, a large local SFX library, and audio/video review tools. A separate configured renderer is needed to render video frames.

</div>

## Why Choose `motionai`?

- **Editing References:** Six portrait clips: three faceless and three presenter-led. Their metadata and visual notes are in [`REFERENCE-VIDEO-ANALYSIS.md`](references/REFERENCE-VIDEO-ANALYSIS.md); generate contact sheets with `python scripts/inspect_references.py`.
- **TinyASR STT:** `scripts/transcribe_tinyasr.py` saves a reviewed transcript starting point and word timing JSON from local audio/video. Install TinyASR separately; first use may download model files.
- **Premium SFX, deliberately placed:** Search the 75 hand-picked `curated-premium` cues first, audition choices, and place each to a specific visual event with a labeled cue sheet. Use real local recordings only, keep the mix sparse, then mix and inspect with `ffmpeg` tools. The catalog and tier do not grant usage rights.
- **Full-Skill Inspection:** Always loads **all 9 folders** (`BG/`, `SFX/`, `styles/`, `fonts/`, `engine/`, `references/`, `scripts/`, `workflows/`, `server/`), never just one file.
- **60 FPS SaaS Camera Motion:** Dolly push-ins, whip-pans, zoom-through morphs, 2.5D tilts, parallax & masked reveals ([`premium-saas-motion.md`](references/premium-saas-motion.md)).
- **Four `BG/` Backgrounds:** Catalogued surfaces that can be used by the chosen renderer without stretching.
- **Image Helper:** Supports background removal/color-keying, transparent-margin trimming, padding, and resizing. It does not identify and remove arbitrary clutter.
- **Audio and QC Utilities:** Mix local SFX and optionally preserve source-video audio; inspect an existing render for metadata, loudness, peaks, black/frozen sections, and contact-sheet review.

| Feature | Generic AI Prompt | `motionai` v2.2 |
|---------|-------------------|-----------------|
| References | Blind text guesses | Real `references/faceless-editing-videos/` contact sheets |
| Sound effects | Synthesized beeps | **6,061 real SFX**, `ffmpeg` mix, memes blocked |
| Context | Single file/prompt | **All 9 skill folders** inspected first |
| Motion & BG | 24–30 fps flat slides | Style guidance for smooth motion + `BG/` |
| Images | Watermarks / white boxes | Clean sourcing + background removal |
| QC | Ships unchecked | Post-render inspection + fix loop |

## Workflow

```mermaid
flowchart LR
    A["Brief + verified copy"] --> B["Inspect styles and reference clips"]
    B --> C["Author story.js with a configured renderer"]
    C --> D["Render silent video"]
    D --> E["Mix local SFX with ffmpeg"]
    E --> F["Inspect and review output"]
```

## Install and Quick Start

Read [`INSTALL.md`](INSTALL.md) for Claude Code, Codex, and cross-agent install steps. GitHub hosting alone does not activate the skill. For project use, install the whole repository under the agent's skill directory.

**1. Install the skill from GitHub for Claude Code or Codex:**

```bash
npx skills add code-Sangam/motionai --skill motionai -a claude-code
npx skills add code-Sangam/motionai --skill motionai -a codex
```

**2. Invoke it:**

```text
/motionai create a 30s 60 FPS SaaS launch video about <your topic>
```

> Install TinyASR per `INSTALL.md` for speech transcription. The setup checker reports helper dependencies. A separate renderer is needed to turn `story.js` into video frames.

## Styles & Fonts

- **7 Style Engines ([`STYLES.md`](STYLES.md)):** `creator-motion-graphics` (`Background_Image_3.jpg`), `clean-tech` (`1`/`4`), `software-walkthrough` (`2`/`4`), `data-story` (`3`/`4`), `warm-canvas` (`2`), `chalk-talk` (slate), `pop-info` (`1`).
- **14 Bundled Font Families ([`font-catalog.md`](references/font-catalog.md)):** `Anton`, `Archivo`, `Cabin Sketch`, `DM Mono`, `DM Sans`, `Fraunces`, `Fredoka`, `IBM Plex Mono`, `Instrument Serif`, `Inter`, `Inter Tight`, `JetBrains Mono`, `Kalam`, `Noto Sans Devanagari`.
- **Skill Folders (no `logo/`):** `BG/` (4 images), `SFX/` (6,061 audio files, 20 folders), `styles/` (7), `fonts/` (14), `engine/`, `references/`, `scripts/`, `workflows/`, `server/`, plus [`SKILL.md`](SKILL.md), [`skill.json`](skill.json), `check_skill.py`.

---

**License:** Skill code and documentation are MIT licensed. Media assets may have separate licenses; see [`LICENSE`](LICENSE) and check asset permissions before use.
