# SFX Mapping & Selection Guide (`motionai`)

> **Important:** The style `base.js` files still define procedural `k.play(...)` functions for legacy compatibility, **but `motionai` forbids using synthesized `k.play()` audio as the video's primary SFX track.** Always inspect `SFX/SFX-INDEX.md` and `SFX/SFX-CATALOG.json`, choose real local files, and mix them with **`ffmpeg`** via `scripts/mix_sfx_ffmpeg.py`.

## Step 1: Query the Organized `SFX/` Library

```bash
# Overview of every organized category & file count
python scripts/query_sfx.py --categories

# Pro-safe UI & pop sounds (excludes Anime & Memes)
python scripts/query_sfx.py --pro-only --category "Ui Sound Effects" --limit 25
python scripts/query_sfx.py --pro-only --recommended card-pop --limit 15

# Smooth transitions & risers
python scripts/query_sfx.py --pro-only --search "smooth whoosh" --limit 15
python scripts/query_sfx.py --pro-only --category "Risers" --limit 15
```

## Step 2: Visual Event → Real `SFX/` Category Mapping

| Visual Event | Recommended `SFX/` Category | Hand-Picked `curated-premium` Starters | Timing & Gain Rule |
|--------------|-----------------------------|----------------------------------------|--------------------|
| Hero headline / kinetic slam | `Impacts & Booms/` or `Clicks/` | `Clicks/Cinematic Click.wav`, `Impacts & Booms/*boom*` | Exact settle frame; gain `0.65–0.85` |
| UI modal / app launch / window open | `Ui Sound Effects/` or `Pop/` | `Ui Sound Effects/UI Premium Open.wav`, `Ui Sound Effects/Ui Open.wav`, `Pop/Sweet UI Open.wav` | Window opens / settles; gain `0.70–0.85` |
| Card / chip / pill / node reveal | `Pop/` | `Pop/Premium And Smooth Pop.wav`, `Pop/Smooth Pop.wav`, `Pop/Slow And Smooth Pop.wav` | Element scale settle; gain `0.55–0.75` |
| Cursor click / toggle / button press | `Clicks/` or `Ui Sound Effects/` | `Ui Sound Effects/Ui Digital Click.wav`, `Ui Sound Effects/Ui Enter.wav`, `Clicks/High Click.wav`, `Clicks/mouse-click-198485.wav` | Exact click frame (`±1f`); gain `0.60–0.80` |
| Scene transition / whip-pan / camera move | `Whooshes/` | `Whooshes/Smooth And Fast Whoosh.wav`, `Whooshes/Smooth Like A Butter Whoosh.wav`, `Whooshes/Cinematic Fast Whoosh.wav` | Peak aligned on cut midpoint; gain `0.55–0.75` |
| Long zoom-through / editorial sweep | `Whooshes/` | `Whooshes/Cinematic Long Whoosh.wav`, `Whooshes/Cinematic Low Whoosh.wav`, `Whooshes/Whoosh Deep Short.wav` | Span entire move, trimmed cleanly; gain `0.50–0.70` |
| Tension buildup / hook lead-in | `Risers/` | `Risers/Premium Riser.wav`, `Risers/Smooth Riser.wav` | End exactly on reveal frame; gain `0.45–0.65` |
| Counter ticks / telemetry / chart draw | `Data Collect/` | `Data Collect/Cinematic Data Collect 2.wav`, `Data Collect/Data Collect.wav`, `Whooshes/Data_Whoosh.wav` | Only when value changes (max 8–10/s); gain `0.35–0.50` |
| Revenue / ROI / pricing milestone | `Money/` | `Money/Cinematic Money 1.wav`, `Money/Cinematic Money 2.wav` | Number lock moment; gain `0.60–0.80` |
| Screenshot / freeze-frame / snapshot | `Camera Shutters/` | `Camera Shutters/Smooth Cammera Shutter.wav`, `Camera Shutters/Camera Shutter.wav` | Exact flash frame; gain `0.60–0.75` |
| Typing / code / chalk / pen writing | `Keyboard & Typing/` | Query `--category "Keyboard & Typing"` | Loop trimmed to exact typing span; gain `0.35–0.50` |
| Digital glitch cut / error state | `Glitches & Digital/` or `Ui Sound Effects/` | `Ui Sound Effects/Ui Glitch Click.wav`, `Ui Sound Effects/Ui Glitch, Flicker, Text  (2).wav` | Short cut only (0.15–0.4s); gain `0.50–0.70` |
| Subtle process / machine / workflow step | `Gear/` | `Gear/Smooth And Premium Gear.wav`, `Gear/Soft Gear 1.wav` | Background texture under motion; gain `0.30–0.45` |
| Paper slide / film burn / editorial card | `Paper & Foley/` | Query `--category "Paper & Foley"` | Exact card slide; gain `0.40–0.55` |
| Low ambient bed (optional, very subtle) | `Ambience & Drones/` | Query `--category "Ambience & Drones"` | Very low bed (`0.12–0.22`) with long fade in/out |

### Category to AVOID in Professional / SaaS Videos
- **`SFX/Anime & Memes/`** — Isolated intentionally so meme, anime, cartoon, fart, horn, and game clips never accidentally enter a professional video.

## Step 3: Build `sfx-cues.json` & Mix with `ffmpeg`

```bash
python scripts/mix_sfx_ffmpeg.py --cues sfx-cues.json --duration 30 --video silent_60fps.mp4 --out final.mp4
```

Key hygiene rules:
- **Max 2 prominent SFX** simultaneously.
- **Trim long tails** and add micro fades (`fade_in: 0.008`, `fade_out: 0.06`).
- **Stereo pan thoughtfully** (`-0.35` left-side card, `0.0` center hero, `+0.35` right-side card).
- **Target loudness**: `-14.0 LUFS`, true peak `<= -1.0 dBTP`.
- Verify every cue in `scripts/inspect_video.py --cues sfx-cues.json`.
