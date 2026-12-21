# Post-Render Video & SFX Quality Control (QC) Checklist

**MANDATORY:** After rendering `final.mp4`, you MUST inspect the actual video before delivering it to the user. If ANY issue, cheap edit, error, clipping, or weak/misplaced SFX is found — **fix it and re-render**.

## Step 1: Run Automated Inspection (`ffmpeg` + `ffprobe`)

```bash
python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
```

This generates:
- `qc_report/inspect_summary.json` — codec, resolution, **FPS** (verify `>= 60` for smooth motion!), duration, bitrate, audio sample rate, **integrated loudness (target `-14 LUFS` ± 1.5)**, **true peak (`<= -1.0 dBTP`, no clipping!)**, silence gaps, black frames, and frozen frame alerts.
- `qc_report/inspect_contact.png` — high-res timestamped contact sheet of frames across the entire video (including hook, every transition, midpoint, and outro!).

## Step 2: Visually Inspect `qc_report/inspect_contact.png`

Open `inspect_contact.png` and verify every single item:
- [ ] **Background**: video uses a real background from `BG/` (no lazy flat `#000`/`#fff` fill, no ugly stretching, no banding).
- [ ] **Typography & Safe Margins**: no text cut off, no overlapping lines, high contrast, readable at phone size, max 2 font families per scene (2–3 across the whole video).
- [ ] **Images & Logos**: every external image/logo is crystal-clear, **non-watermarked**, **background removed / cleanly filtered** (no ugly white/black box or halo artifacts!), and aspect-ratio preserved.
- [ ] **SaaS Animation Craft**: camera angles, 2.5D depth/parallax, smooth easing, masked reveals, zero cheap linear slides or boring PowerPoint-like static layouts.
- [ ] **Frame Rate & Smoothness**: rendered at **60 FPS** with zero stutter, zero frozen/dead sections, zero accidental black flash frames.
- [ ] **No Visual Bugs**: no spelling errors, no NaN/undefined text, no placeholder text (`lorem ipsum`, `Beat 1`), no unverified/fabricated statistics.

## Step 3: Audio & SFX Audit

- [ ] **NO Voiceover** (for script/topic/motion-graphics mode) — clean visual + real SFX mix only.
- [ ] **Real `SFX/` Files Only**: every cue in `sfx-cues.json` points to an actual verified file inside `SFX/`, NOT procedural `k.play()` synthesis.
- [ ] **No Meme/Cheap SFX**: zero sounds from `SFX/Anime & Memes/` (unless the user explicitly requested a meme edit).
- [ ] **Exact Timeline Sync**: every SFX attack transient aligns within `±1–2 frames` (~16–33 ms at 60 FPS) of its visual event (`TL`/`CUTS`).
- [ ] **Sparse & Clean**: max 2 prominent SFX simultaneously, no cluttered spam, trimmed tails, short fade-in/fade-out (no clicks/pops!), intentional quiet space between beats.
- [ ] **Balanced Levels**: integrated loudness around `-14 LUFS`, true peak `<= -1.0 dBTP`, zero distortion or clipping.

## Step 4: Fix & Re-Render Loop

If **ANY** box above fails:
1. Document exactly what failed and at what timestamp (e.g., `t=4.2s: whoosh starts 0.3s too late`, `t=7.5s: card image has white halo edge`, `t=11.0s: headline looks flat with no camera move`).
2. Fix the exact source file (`story.js`, `assets/clean/*`, `sfx-cues.json`, or `ffmpeg` filter flags).
3. Re-render `final.mp4` at **60 FPS** with `ffmpeg`-mixed real SFX.
4. Re-run `python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report` and re-check `inspect_contact.png` until **100% pass**.
5. Report ONLY the verified files actually created and inspected.
