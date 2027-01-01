# Motionai Video Studio

This folder is a motion graphics skill library and authoring toolkit. It contains seven style engines, bundled fonts and backgrounds, six visual references, a local SFX catalog, and utilities for preparing assets, mixing audio, and inspecting rendered video.

## Current capabilities

- `auto-video-editor.py --script ...` creates a starter `story.js` from supplied text. It does not browse or render a video. `scripts/transcribe_tinyasr.py` uses the separately installed TinyASR CLI for local speech transcription.
- `scripts/inspect_references.py` inventories the skill, probes clips from `references/faceless-editing-videos/` and `references/faced-reference-videos/`, and creates contact sheets.
- `scripts/query_sfx.py` searches the bundled sound catalog.
- `scripts/mix_sfx_ffmpeg.py` mixes selected local SFX into an already rendered video. Use `--preserve-video-audio` when the source video contains speech that should remain.
- `scripts/filter_image.py` removes a background when possible and can trim transparent margins, pad, and resize. It does not remove arbitrary clutter.
- `scripts/inspect_video.py` checks a rendered video and creates a contact sheet for visual review.

## Suggested workflow

1. Ask for source type, duration, aspect ratio, style, and tone.
2. Research topic claims with an available tool. For local footage, run TinyASR and review/correct the transcript before using word timing. Verify the copy.
3. Inspect the skill and both reference folders. Read `references/REFERENCE-VIDEO-ANALYSIS.md`.
4. Choose a style and author a deterministic `story.js` using the style's `base.js` and `style.md`.
5. Render frames with a separately configured renderer. The bundled Python tools do not perform this step.
6. Search and audition curated-premium SFX from the local library first, create `sfx-cues.json`, and mix them with `scripts/mix_sfx_ffmpeg.py`. Premium is a curation label, not a license grant.
7. Run `scripts/inspect_video.py` on the actual output, review its contact sheet and report, and fix any issues with the renderer.

## Useful commands

```bash
python scripts/setup_env.py
python scripts/inspect_references.py
python scripts/query_sfx.py --pro-only --categories
python auto-video-editor.py --script "Reviewed script text" --duration 30
python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --video silent.mp4 --out final.mp4
python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
```

Only describe files as rendered, mixed, transcribed, researched, or inspected when that work was actually completed.
