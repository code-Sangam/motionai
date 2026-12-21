# AI Video Editor Workflow

Complete automated workflow for generating professional motion graphics videos from scripts or raw video.

## 🎬 How to Use

1. Place this skill folder in your AI coding environment
2. Start with: "Edit my video" or "Create motion graphics"
3. Follow the interactive questions below
4. Receive a polished final video

## ❓ Question Flow

### Question 1: What's the input?
- **Option A**: Raw video file (talking head recording)
  - AI will transcribe, cut silences/mistakes, add graphics
- **Option B**: Video script (text only)
  - AI will generate full motion graphics from scratch
- **Option C**: Audio file
  - AI will add motion graphics to audio track

### Question 2: What's the video category?
- **Option A**: Explainer (speaker stays central with clean overlays)
  - Best style: Warm Canvas or Chalk Talk
  - Focuses on the speaker with minimal graphics
  
- **Option B**: Complete Motion Graphics (full-screen animation)
  - Best style: Creator Motion Graphics, Clean Tech, or Pop Info
  - Graphics replace the speaker entirely
  
- **Option C**: Motion Graphics + Explainer (hybrid)
  - Uses Warm Canvas (PiP canvas with cards)
  - Speaker stays on screen with graphics around them

### Question 3: Target topic/keyword
- Enter the main subject (e.g., "How to grow email list", "Data privacy tips")
- AI uses this for color schemes, graphics, and content

### Question 4: Duration preference
- Short: 10-15 seconds
- Medium: 15-30 seconds  
- Long: 30+ seconds
- Auto: Match topic complexity

### Question 5: Tone (optional)
- Professional / Casual / Energetic / Calm

## 🔄 Automated Process

Once questions are answered, the AI runs this pipeline:

```
1. TRANSCRIPTION (if raw video)
   └── Whisper → transcript.txt

2. FULL SKILL & REFERENCE INSPECTION (ALL FOLDERS)
   └── Run: python scripts/inspect_references.py (inspects ALL folders + references/Referances_video/)
   └── Read references/REFERENCE-VIDEO-ANALYSIS.md and visually inspect contact sheets
   └── Identify key points, beats, pacing, and structure

3. STYLE SELECTION
   └── Match category to best style
   └── Load base.js (engine, SFX, helpers)

4. TIMING & STRUCTURING
   └── Create SPANS (when graphics appear)
   └── Define TL (timeline markers)

5. GRAPHICS GENERATION
   └── Generate scene functions
   └── Create beat-based animations
   └── Apply style-specific animations

6. SOUND SCORE (REAL SFX/ ONLY — NO VOICEOVER, NO SYNTHESIS)
   └── Inspect SFX/SFX-INDEX.md & query SFX/SFX-CATALOG.json (scripts/query_sfx.py --pro-only)
   └── Build sfx-cues.json synced to exact TL/CUTS timestamps (max 2 simultaneous, no spam)
   └── Never pick SFX/Anime & Memes/ for pro videos; never synthesize primary SFX with k.play()

7. RENDERING (60 FPS + BG/ + FFmpeg)
   └── Check/install dependencies (python scripts/setup_env.py)
   └── Composite over a background from BG/ (BG/BG-CATALOG.md, never stretched)
   └── Fetch clean non-watermarked internet images & remove backgrounds first (scripts/filter_image.py)
   └── Render frames at 60 FPS with SaaS camera choreography (references/premium-saas-motion.md)
   └── Mix real SFX & encode final.mp4 via ffmpeg (scripts/mix_sfx_ffmpeg.py, -14 LUFS, crf 16)

8. POST-RENDER INSPECTION & FIX LOOP
   └── Run: python scripts/inspect_video.py final.mp4 --cues sfx-cues.json --out qc_report
   └── Visually inspect qc_report/inspect_contact.png & inspect_summary.json
   └── Fix any bug, cheap edit, halo, low FPS, clipping, or misplaced SFX and re-render

9. OUTPUT
   └── final.mp4 (60 FPS polished video with real ffmpeg-mixed SFX)
   └── contact.png / qc_report/inspect_contact.png (verified preview sheet)
   └── sfx-cues.json & assets-sources.md (accurate source & audio logs)
```

## 📦 What's Included in Each Style

### Creator Motion Graphics
- Kinetic typography animations
- Punch zooms, shakes on emphasis
- Yellow highlighters, red strikes
- Rolling counters for numbers
- Whoosh/glitch scene transitions

### Warm Canvas
- Picture-in-picture speaker placement
- Chapter cards with titles
- Side chips and overlays
- Soft serif captions
- Clean fade transitions

### Chalk Talk
- Hand-drawn chalk animations
- Scribble circle/arrow effects
- Darkboard background
- Educational pacing

### Clean Tech
- Crisp UI cards
- Code-like typography
- Dark mode aesthetic
- Button/click animations

### Software Walkthrough
- Browser/phone mockups
- Cursor movement paths
- Screen recording style
- Click animations

### Data Story
- Chart building animations
- Number counter roll-ups
- Table reveals
- Data-centric colors

### Pop Info
- Flat illustrated scenes
- Character art
- Playful animations
- Bright color palette

## 🎵 Pre-Recorded SFX Library

The skill includes 75+ pre-recorded sound effects:

| Category | Use Case |
|----------|----------|
| Clicks | Button presses, item selections |
| Whooshes | Transitions, scene changes |
| Pops | Card appearances, highlights |
| Risers | Tension build-up, hooks |
| Gear | Mechanical, technical |
| Money | Growth, success moments |
| Data Collect | Information gathering |

See `SFX-MAPPING.md` for detailed mappings to synthesized sounds.

## 🎨 Font Resources (14 bundled font families)

| Font | Use Case |
|------|----------|
| Anton | Bold statements |
| Instrument Serif | Emotional phrases |
| Inter | UI, captions, body |
| DM Sans | Clean tech styles |
| DM Mono | Code/monospace |
| Fraunces | Warm Canvas serif |
| Cabin Sketch | Chalk Talk |
| Kalam | Handwritten |
| Archivo | Data Story headlines |
| IBM Plex Mono | Data/code |
| Fredoka | Pop Info (casual) |
| Noto Sans Devanagari | Hindi captions |
| Inter Tight | Compact display headlines |
| JetBrains Mono | Code and technical labels |

The names in the supplied specimen image are optional ideas, not bundled font files. Use multiple complementary families in each video, choosing about 2-3 to match the scenes' moods or purposes. Keep captions and recurring labels consistent, use 1-2 families per scene, and reserve decorative faces for short accents. See references/font-catalog.md for the complete catalog and availability guidance.

## 🚀 Quick Start Commands

After pasting this folder:

```bash
# Test the workflow
python "SKILL/workflows/auto-video-editor.py" --test

# Full video from raw video
python "SKILL/workflows/auto-video-editor.py" "my-video.mp4" --style auto --category explainer

# Script-only mode
python "SKILL/workflows/auto-video-editor.py" --script "How to grow your email list in 3 steps" --duration 30

# Check installed fonts
python "SKILL/workflows/check-fonts.py"

# List available styles
python "SKILL/workflows/list-styles.py"
```

## 📋 Example Workflow

**User**: "Create a 30-second motion graphics video about growing an email list"

**AI**: 
1. "I'll create this for you. First, do you have a raw video, or should I generate graphics from script?"
2. **User**: "Generate from script"
3. "What style? (A) Explainer with speaker, (B) Full motion graphics, (C) Hybrid"
4. **User**: "B - Full motion graphics"
5. **AI**: [Generates story.js, renders frames, mixes SFX, outputs final.mp4]

## ⚙️ Configuration File

Edit `skill.json` to customize:
- Default style mappings
- Font configurations
- SFX preferences
- Color schemes
- Pace settings (tight/natural)

## 🔄 Integration Points

This skill integrates with:
- **Whisper** (transcription)
- **ffmpeg** (video processing)
- **Headless Chromium** (frame rendering)
- **Python** (pipeline automation)

Ready to receive your video script or raw video!

## 🎬 `motionai` Professional Execution (same workflow, 10 strict rules)

Keep the exact question flow above unchanged. Load `SKILL.md` (skill name: **`motionai`**) and follow all 10 non-negotiable rules:
1. Run `python scripts/setup_env.py` first; ensure **`ffmpeg`/`ffprobe`** are installed and used.
2. Research live, primary sources for topic mode — never treat helper-script samples as facts.
3. **NO voiceover** in script/topic/motion-graphics mode; **MUST use a background from `BG/`** (`BG/BG-CATALOG.md`).
4. Fetch clear, **non-watermarked** internet images/logos, **remove backgrounds & clutter first** (`scripts/filter_image.py`), stage cleanly, and log `assets-sources.md`.
5. Build **premium SaaS-like animations with camera angles** (dolly, zoom-through, whip-pan, 2.5D tilt, parallax, SaaS easing) following `references/premium-saas-motion.md` and the rest of `references/`.
6. Render at **`60 FPS`** for smooth, animated motion graphics.
7. Inspect `SFX/SFX-INDEX.md` and query `SFX/SFX-CATALOG.json` (`scripts/query_sfx.py --pro-only`) BEFORE picking sounds.
8. **MUST use real local files from `SFX/`** mixed with **`ffmpeg`** (`scripts/mix_sfx_ffmpeg.py`) — DO NOT synthesize primary SFX with `k.play()`, avoid `SFX/Anime & Memes/` in pro videos, max 2 simultaneous SFX, exact `TL`/`CUTS` sync, `-14 LUFS`.
9. After rendering, **MUST run `scripts/inspect_video.py`**, inspect `qc_report/inspect_contact.png` + loudness/FPS/sync metrics, and fix + re-render if ANY issue or cheap edit is found.
10. Report only deliverables actually created and verified.
