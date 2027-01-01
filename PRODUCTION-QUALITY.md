# Production Quality Standard (`motionai`)

Use this standard with the selected style engine and a configured frame renderer. The bundled Python utilities do not create a complete video by themselves.

## Inspect references

Run `python scripts/setup_env.py` and `python scripts/inspect_references.py`. Review every contact sheet generated under `qc_report/references/` for clips in both `references/faceless-editing-videos/` and `references/faced-reference-videos/`. Read `references/REFERENCE-VIDEO-ANALYSIS.md` and compare the visual pacing, framing, typography, and graphic density to the user's requested format.

## Story and sources

- Topic-only videos need live research with reliable sources. Do not use sample values or scaffold copy as facts.
- For local raw footage with speech, use `scripts/transcribe_tinyasr.py` after TinyASR is installed, then manually review transcript text and word timestamps before editing.
- Keep animation and SFX cues on one timeline and make each frame deterministic from its time value.
- Keep generated voiceover off by default. Preserve original source speech when the user supplies footage and requests an edit.

## Backgrounds and images

- Use a suitable image from `BG/` and preserve its aspect ratio.
- `scripts/filter_image.py` supports background removal, color-key removal, transparent margin trimming, padding, and resizing. It does not remove arbitrary objects; crop or retouch clutter separately and inspect the output.
- Reject watermarked assets. Record external asset sources and usage notes.

## Motion and typography

Follow `references/premium-saas-motion.md` and the selected style's `style.md`. Use readable type, safe margins, motivated transitions, and a restrained set of font families. Render at 60 FPS when the configured renderer supports it; do not claim a frame rate without checking the output.

## Audio

Search the `curated-premium` tier first, audition appropriate real local files from `SFX/`, and create `sfx-cues.json`. If no suitable cue exists, search `saas-ui`, `pro-motion`, then `cinematic-pro`. A tier is a curation label and does not grant a license. `scripts/mix_sfx_ffmpeg.py` checks cue overlap and confines files to the bundled SFX folder. Use `--preserve-video-audio` when the source video's audio should remain. Listen to the resulting mix and check loudness and true peak with the inspector.

## Post-render review

Only run QC after a real render exists:

```bash
python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
```

Review `qc_report/inspect_contact.png` and `inspect_summary.json`, then fix the actual source of any issue and inspect the new render. The automated report cannot replace visual and listening review.
