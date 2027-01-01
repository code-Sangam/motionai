# Quick Paste — `motionai`

Use this folder as the motion graphics authoring skill and follow `SKILL.md` and `WORKFLOW.md`.

1. Use details already supplied for source type, duration and aspect ratio, style, and tone; ask only for missing choices.
2. Inspect all skill assets plus clips in `references/faceless-editing-videos/` and `references/faced-reference-videos/`. Run `python scripts/inspect_references.py`, review its contact sheets, and read `references/REFERENCE-VIDEO-ANALYSIS.md`.
3. Research topic claims with an available research tool. For local raw footage with speech, run `scripts/transcribe_tinyasr.py` after TinyASR is installed, then review transcript text and word timing. Verify all copy and data.
4. Pick a bundled style and create `story.js` from the supplied script. The bundled CLI only creates a starter scaffold and does not perform live research or complete frame rendering.
5. Use a configured renderer to create video frames. Follow the chosen aspect ratio and render at 60 FPS when supported.
6. Search curated-premium SFX first, audition a fitting local recording, and mix only actual files from `SFX/` with `scripts/mix_sfx_ffmpeg.py`. Pass `--preserve-video-audio` when original speech should remain. The tier label does not grant a license.
7. Use `scripts/filter_image.py` for background removal and margin trimming, then inspect the result. Remove arbitrary clutter separately.
8. Run `scripts/inspect_video.py` on an actual render; review the contact sheet and report and fix issues before delivery.
9. Report only outputs that were actually created and inspected.

Install the whole skill folder as documented in `INSTALL.md`. A GitHub link alone does not activate it; the agent needs a supported skill installer or skill directory.

Useful commands:

```bash
python scripts/setup_env.py
python scripts/inspect_references.py
python scripts/query_sfx.py --pro-only --categories
python auto-video-editor.py --script "Reviewed script text" --duration 30
python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --video silent.mp4 --out final.mp4
python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
```
