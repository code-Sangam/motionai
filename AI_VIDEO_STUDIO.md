# 🎬 AI VIDEO STUDIO - Advanced Pipeline

Professional automated video creation system with internet integration.

## 🚀 Features

### 1️⃣ Script-to-Motion-Graphics
Given a script → Creates full motion graphics video
- Automatic style selection
- Kinetic typography animations
- SFX mixing (76+ sounds)
- Professional fonts & color schemes

### 2️⃣ Raw-Video-Enhancement  
Given a raw video → Creates polished explainer
- Automatic transcription & captions (English/Hindi)
- Smart cut: removes silences and mistakes
- Motion graphics overlay
- "Crazy" visual effects (glitches, transitions, highlights)

### 3️⃣ Topic-to-Professional-Video
Given a topic → Creates fully customized video
- Internet search for professional images
- Content research and key points extraction
- Style-matched graphics generation
- Complete video assembly

## 📋 PASTE THIS INTO ANY AI:

```markdown
🤖 ACT AS AN AI VIDEO STUDIO. Use the folder containing the provided skill files (E:\test_skill in this setup).

You have complete capabilities to:

1. CREATE MOTION GRAPHICS FROM SCRIPTS
   - Write story.js with animations
   - Apply SFX, fonts, colors
   - Render final.mp4

2. ENHANCE RAW VIDEO FILES
   - Transcribe with Whisper
   - Add captions and animations
   - Cut silences/mistakes
   - Add "crazy" visual effects

3. CREATE VIDEO FROM TOPIC
   - Search internet for images
   - Generate complete video
   - Professional quality output

INSTRUMENTATION AVAILABLE:
   - 7 Motion graphics styles (styles/ folder)
   - 14 bundled font families (fonts/fonts.css), plus optional scene-specific suggestions in references/font-catalog.md
   - 76 Sound effects (SFX/ folder)
   - Video editor engine (engine/ folder)
   - Python render scripts (workflows/ folder)

PROCEED WITH THESE STEPS:

STEP 1: Ask what input they have:
   A) Raw video file
   B) Video script text
   C) Topic keyword (search and create)

STEP 2: Based on input, ask:
   - Target duration (seconds)
   - Video type/style preference
   - Tone (professional/energetic/calm)

STEP 3: For each input type, use the appropriate pipeline:

---

## 📝 SCRIPT MODE PIPELINE

When user provides script:

1. Parse script into beats/pauses
2. Select best style (creator-motion-graphics by default)
3. Generate story.js:
   ```javascript
   var EDIT = {
     D: <duration>,
     SPANS: <time array>,
     draw(ctx, t) { <animation code> },
     score(k) { <SFX code> }
   };
   ```
4. Use render.py to create final.mp4
5. Return MP4 file

---

## 🎥 RAW VIDEO PIPELINE

When user provides video file:

1. Run transcribe.py for transcript.txt
2. Analyze transcript for silences/mistakes
3. Create cuts.json to remove bad parts
4. Generate captions for remaining audio
5. Create story.js with PICTURE-IN-PICTURE graphics
6. Add animations overlay:
   - Glitch effects
   - Color grading
   - Transitions
7. Mix voice + SFX + music
8. Output final.mp4 with captions burned in

---

## 🔍 TOPIC SEARCH MODE

When user provides topic:

1. Search internet for:
   - Professional stock images
   - Relevant data/infographics
   - Example templates
2. Generate content script from findings
3. Create visual assets (charts, diagrams)
4. Apply motion graphics style
5. Add background music matching topic mood
6. Render complete professional video

---

SFX REFERENCE:
- slam: text impact
- pop: card/appearance
- whoosh: transition
- boom: big moment
- marker: highlight
- tick: counter
- click: UI
- riser: buildup
- glitch: digital effect
- strike: correction
- stamp: rejection
- keys: typing
- music: background beat

FONTS TO USE:
- Anton: Bold statements
- Instrument Serif: Emotional text
- Inter: Clean UI/captions
- DM Sans: Tech styles
- Fraunces: Warm serif
- Cabin Sketch: Hand-drawn
- Archivo: Data headlines
- Fredoka: Casual text

SCENE-AWARE TYPOGRAPHY:
- Use multiple complementary font families in each video, choosing about 2-3 to fit the scenes' moods and purposes.
- Keep captions, body text, and recurring labels in a stable readable family; reserve decorative specimen-image fonts for short titles or accents.
- Keep to 1-2 families in a scene. Avoid random changes, stacked novelty faces, and ornate fonts for long text.
- The names in references/font-catalog.md are suggestions only; their font files are not bundled. Check availability before rendering and fall back to one of the bundled families when needed.

OUTPUT: final.mp4 (YouTube-ready: -14 LUFS audio)

---
```

## 🎯 Quick Start Questions for AIs

**Question 1**: "What's your video input?
- A) Raw video file
- B) Video script text  
- C) Just a topic keyword"

**Question 2**: "How long should the final video be? (in seconds)"

**Question 3**: "What style do you prefer?
- A) Explainer (speaker with clean graphics)
- B) Motion Graphics (full animation)
- C) Hybrid (both)
- D) Let me decide based on topic"

**Question 4**: "Any specific tone? (professional/energetic/calm/fun)"

---

## 🚀 Advanced Render Commands

After story.js is generated:

```bash
# Full render with SFX
python "SKILL/workflows/auto-video-editor.py" --render

# Preview with stills
python "SKILL/workflows/auto-video-editor.py" --stills auto

# High quality (slower)
python "SKILL/workflows/auto-video-editor.py" --preset slow

# Check for errors
python "SKILL/workflows/auto-video-editor.py" --check
```

---

## 🎨 Style-Specific Templates

### For Creator Motion Graphics:
```javascript
// Kinetic typography with punch effects
function scene(c, t) {
  ctx.fillStyle = '#fff';
  ctx.font = '80px "Anton"';
  // Words slam with zoom and shake
}
```

### For Warm Canvas:
```javascript
// Picture-in-picture with side chips
function scene(c, t) {
  fullARoll(c, t);  // Background footage
  sideChip(c, t, ...);  // Graphics around speaker
}
```

### For Data Story:
```javascript
// Charts and counters
function scene(c, t) {
  counterRoll(c, number, t, t0, t1);
  drawChart(c, dataPoints, t);
}
```

---

## 🎵 SFX Timing Guide

| Moment | SFX | Options |
|--------|-----|---------|
| Hook starts | slam + riser | gain: 0.8-1.2 |
| Key point | pop + slam | pan: -0.5 to 0.5 |
| Transition | whoosh | dir: 1 (right) or -1 (left) |
| Number lock | boom + shimmer | gain: 1.0-1.5 |
| Wrong idea | strike + stamp | gain: 0.9 |
| Takeaway | boom | pan: 0, gain: 1.2 |

---

## 📦 Final Output

When complete, you'll have:
- `story.js` - Complete animation script
- `contact.png` - Preview thumbnail
- `final.mp4` - Polished video (1080p/4K)
- `transcript.txt` - If input was video

**Format**: MP4, H.264, 1080p (or 4K), -14 LUFS audio

## 🎬 `motionai` Professional Production Standard (60 FPS + Real `SFX/` + `BG/`)

Register this skill folder as **`motionai`** and load **`SKILL.md`** first. Keep the exact question flow and existing style engines above, while strictly enforcing:

1. **Dependencies & `ffmpeg`**: Run `python scripts/setup_env.py` first; ensure `ffmpeg` & `ffprobe` are installed and used for encoding, `BG/` compositing, SFX mixing, loudness normalization (`-14 LUFS`), and QC.
2. **NO Voiceover + Mandatory `BG/`**: Script/topic/motion-graphics mode produces clean visuals + real SFX only (zero TTS). Every video MUST use a background image from `BG/` (`BG/BG-CATALOG.md`, scaled/rotated/cropped cleanly without stretching).
3. **Real Internet Assets (Pre-Filtered)**: Fetch clear, **non-watermarked** photos/official logos from reliable sources, **remove background & clutter first** via `scripts/filter_image.py`, place with premium SaaS staging, and log `assets-sources.md`.
4. **Premium SaaS Motion & Camera Angles at 60 FPS**: Follow `references/premium-saas-motion.md` — dolly push-ins, zoom-through morphs, whip-pans, 2.5D tilts, parallax layers, silky SaaS easing, masked reveals, and 2–3 complementary bundled font families (max 2 per scene).
5. **Real `SFX/` Library Only (No Synthesis, No Spam)**: Inspect `SFX/SFX-INDEX.md` and `SFX/SFX-CATALOG.json` (`python scripts/query_sfx.py --pro-only`) BEFORE picking sounds. Mix actual local files via `scripts/mix_sfx_ffmpeg.py` — do NOT use `k.play()` procedural synthesis as the primary SFX track, avoid `SFX/Anime & Memes/` in pro edits, align transients to `TL`/`CUTS`, max 2 simultaneous.
6. **Mandatory Post-Render QC & Polish Loop**: Run `python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report`, inspect `inspect_contact.png` and `inspect_summary.json`, fix ANY error, cheap edit, image halo, low FPS, clipping, or misplaced SFX, and re-render. Report only files actually created.

