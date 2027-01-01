# `motionai` Workflow

This folder provides motion graphics styles, examples, local media assets, and helper scripts. The included tools create a `story.js` scaffold, inspect references, transcribe local footage with TinyASR, mix SFX, filter images, and inspect an already rendered video. A separate frame renderer is still needed to create the video itself.

## 1. Gather the edit brief

Identify the source type, duration and aspect ratio, style, and tone from the user's request; ask only for missing details. For topic-only requests, research the topic with an available research tool and verify claims before writing them. For raw footage with speech, transcribe with TinyASR, review/correct its transcript, then use word timings to place captions and cuts. The bundled scaffold generator accepts supplied script text only.

```bash
python scripts/transcribe_tinyasr.py input.mp4 --out project/transcript --model en --language en
```

This writes `project/transcript.txt` and `project/transcript.json`. Install TinyASR separately as documented in `INSTALL.md`; supported wheels require Python 3.12+.

## 2. Inspect the skill and reference clips

```bash
python scripts/setup_env.py
python scripts/inspect_references.py
```

Review both reference folders (`references/faceless-editing-videos/` and `references/faced-reference-videos/`), their generated contact sheets under `qc_report/references/`, and `references/REFERENCE-VIDEO-ANALYSIS.md`. The inspection script probes files and builds sheets; it does not interpret visual style for you.

## 3. Plan and author

Choose one of the seven style engines in `styles/`, read its `style.md` and `base.js`, then use `references/story-guide.md` and `references/premium-saas-motion.md` to author the edit. Keep motion deterministic as a function of time and use only verified copy and data.

The root scaffold tool can start a script:

```bash
python auto-video-editor.py --script "Your reviewed script" --duration 30 --style clean-tech
```

This writes a starter `story.js`; it does not render a video. Review and replace its placeholder drawing before using it in a separately configured renderer.

## 4. Prepare assets and sound

- Choose a supplied `BG/` background and preserve its aspect ratio.
- The image helper removes a background when possible and trims transparent margins. Inspect the output and remove unwanted objects manually when needed.
- Query the `curated-premium` tier first, then `saas-ui`, `pro-motion`, and `cinematic-pro` if needed. Listen to shortlisted files and create `sfx-cues.json` with paths inside `SFX/`. Premium is a curation label, not a license grant.

```bash
python scripts/query_sfx.py --pro-only --tier curated-premium --search "soft pop" --limit 20
```
- Render a silent video with a configured renderer. Mix SFX into it with:

```bash
python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --video silent.mp4 --out final.mp4
```

For footage whose original audio must remain, add `--preserve-video-audio`. This mixes the source audio under the SFX; review levels and speech clarity.

## 5. Inspect a real render

```bash
python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
```

Review `qc_report/inspect_contact.png` and `inspect_summary.json`. Fix actual findings, rerender with the configured renderer, and repeat inspection. The inspector checks file metadata and audio/video signals; visual review is still required.

## What the included scripts do

| Tool | Current capability |
|---|---|
| `auto-video-editor.py` | Creates a `story.js` starter from supplied script text |
| `scripts/inspect_references.py` | Inventories folders, probes reference clips, and creates contact sheets |
| `scripts/transcribe_tinyasr.py` | Runs the installed TinyASR CLI on local media and saves text plus word-timed JSON |
| `scripts/filter_image.py` | Background removal or color-key removal, trimming, padding, and resizing |
| `scripts/query_sfx.py` | Searches the local SFX catalog |
| `scripts/mix_sfx_ffmpeg.py` | Mixes local SFX, optionally preserving source-video audio |
| `scripts/inspect_video.py` | Checks a rendered file and creates a review contact sheet |
