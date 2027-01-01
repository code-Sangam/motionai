# Audio Policy for `motionai`

This document enforces the audio rules for all videos created with **`motionai`**.

## Strict Core Audio Rules

### 1. NO Voiceover in Motion Graphics / Script / Topic Mode
- **Script input → NO voiceover** (clean visuals + real `SFX/` mix only).
- **Topic input → NO voiceover** (clean visuals + real `SFX/` mix only).
- **Raw video input → Preserve original audio** when the render includes speech, then mix subtle, balanced real `SFX/` cues under it.
- Never generate TTS or fake narration unless the user explicitly asks for voiceover.

### 2. Real `SFX/` Files ONLY — NEVER Generate/Synthesize Primary SFX
- Every prominent SFX in `final.mp4` **MUST** be a real recorded audio file from the organized `SFX/` folder.
- **Do NOT** use `k.play()` procedural synthesis as the primary SFX track! The style `base.js` files contain legacy Web Audio `k.play()` definitions strictly for backward compatibility — leave `base.js` untouched, leave `EDIT.score(k)` silent/empty when using real SFX, and mix actual audio files with **`ffmpeg`** using `scripts/mix_sfx_ffmpeg.py`.
- Always disclose honestly which real audio files were mixed in `sfx-cues.json`.

### 3. Inspect `SFX/` Before Choosing — Match the Video
1. Read `SFX/SFX-INDEX.md`.
2. Search `SFX/SFX-CATALOG.json` using:
   ```bash
   python scripts/query_sfx.py --pro-only --categories
   python scripts/query_sfx.py --pro-only --category "Ui Sound Effects" --limit 25
   python scripts/query_sfx.py --pro-only --recommended scene-transition --limit 20
   ```
3. Search `curated-premium` first; if no good match exists, search `saas-ui`, `pro-motion`, and `cinematic-pro` in that order. Audition finalists. These curation labels do not grant usage rights; check the file's license/permissions before publishing.
4. **NEVER** pick from `SFX/Anime & Memes/` for professional, SaaS, tech, business, or explainer videos.

### 4. Sparse, Accurate Timeline Placement (No Spam, No Wrong Timing)
- Anchor **every** cue to an exact visual event from `TL` / `CUTS` in `story.js`:
  - **UI click / cursor press** → lands on the exact response frame (`±1 frame` at 60 FPS).
  - **Card / pill / badge pop** → lands right as the element settles.
  - **Scene transition whoosh** → starts slightly before the cut and peaks on the cut midpoint.
  - **Riser / swell** → resolves precisely on the hook impact or key reveal.
  - **Boom / impact** → reserved strictly for the 1–3 biggest moments (hook, key KPI lock, final CTA).
- **Hard limits**:
  - Max **2 prominent SFX** playing simultaneously.
  - Leave **intentional quiet breathing space** between beats.
  - Trim long tails (`trim_start` / `trim_end`) and apply micro fades (`fade_in: 0.008`, `fade_out: 0.06–0.12`) so there are zero clicks or pops.
  - Normalize final mix via `ffmpeg` `loudnorm` to **`-14.0 LUFS`**, true peak **`<= -1.0 dBTP`**.

### 5. Mixing Command (`ffmpeg`)
```bash
python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --duration 30 --video silent_60fps.mp4 --out final.mp4
```

To preserve the audio stream already in a source video, pass `--preserve-video-audio` with `--video`. The mixer combines that stream and the selected SFX before loudness normalization; listen back to confirm speech remains clear.

Example `sfx-cues.json`:
```json
{
  "duration": 20.0,
  "cues": [
    {
      "path": "SFX/Risers/Smooth Riser.wav",
      "time": 0.0,
      "gain": 0.55,
      "pan": 0.0,
      "trim_start": 0.0,
      "trim_end": 1.15,
      "fade_in": 0.05,
      "fade_out": 0.05,
      "label": "Hook lead-in"
    },
    {
      "path": "SFX/Ui Sound Effects/UI Premium Open.wav",
      "time": 1.15,
      "gain": 0.85,
      "pan": 0.0,
      "fade_in": 0.008,
      "fade_out": 0.08,
      "label": "Hero SaaS card settle"
    },
    {
      "path": "SFX/Whooshes/Smooth And Fast Whoosh.wav",
      "time": 4.85,
      "gain": 0.68,
      "pan": 0.2,
      "trim_end": 0.55,
      "fade_in": 0.01,
      "fade_out": 0.08,
      "label": "Camera whip-pan to Scene 2"
    }
  ]
}
```
