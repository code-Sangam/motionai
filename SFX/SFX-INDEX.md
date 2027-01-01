# SFX Library Index & AI Selection Guide

Total organized, deduplicated audio files: **6,061** (1859.3 MB)
- Hand-picked `curated-premium` originals: **75**
- Extracted & organized from `All sfx/` + `NEW SFX ALL/`: **5,986** (14 extracted from single-SFX `.mp4` clips)
- Exact duplicates removed: **480** (196.0 MB saved)

## Strict AI Selection Rules

1. **Inspect `SFX/SFX-CATALOG.json` BEFORE picking any sound.** Filter by `category`, `tier`, `recommended_for`, and `avoid_in_pro == false`.
2. **MUST use real audio files from `SFX/`** — DO NOT generate/synthesize primary SFX with `k.play()` oscillators.
3. **Mix every selected file into `final.mp4` using `ffmpeg`** (`adelay`, `atrim`, `afade`, `volume`, `amix`, `loudnorm=I=-14:TP=-1.5:LRA=11`).
4. **Keep SFX sparse, premium, and perfectly synced** to visual events on the shared timeline (`TL` / `CUTS`). Never stack more than 2 prominent SFX at once.
5. **NEVER pick from `Anime & Memes/`** for professional, SaaS, tech, explainer, or business videos.

The `curated-premium` tier is a sound-selection label only. It does not establish ownership or grant commercial use. Check the applicable source license/permissions before publishing.

## Category Overview

| Category | Files | Size (MB) | Primary Use Case | Safe for Pro SaaS? |
|----------|------:|----------:|------------------|--------------------|
| `Ambience & Drones/` | 301 | 582.6 | Subtle drones, pads, room tone, atmosphere beds | Yes (low level) |
| `Animals & People/` | 205 | 27.0 | Crowds, applause, water, animals, nature | Context only |
| `Anime & Memes/` | 211 | 57.9 | Memes, anime, cartoon, fart, game SFX | **NO — avoid in pro** |
| `Camera Shutters/` | 59 | 10.1 | Camera shutters, flashes, freeze-frames | Yes |
| `Clicks/` | 251 | 7.3 | Cursor clicks, UI taps, switches, toggles | Yes (SaaS core) |
| `Data Collect/` | 180 | 43.4 | Data readouts, ticks, counters, scans, telemetry | Yes (SaaS/Data) |
| `Fire & Electric/` | 121 | 35.3 | Electric sparks, power up/down, fire, explosions | Context only |
| `Gear/` | 267 | 42.2 | Mechanical gears, levers, workflow/machine ticks | Yes (selective) |
| `Glitches & Digital/` | 151 | 217.6 | RGB glitches, digital cuts, static, sci-fi transitions | Yes (tech style) |
| `Impacts & Booms/` | 342 | 201.2 | Headline slams, KPI locks, sub drops, cinematic booms | Yes (hooks/CTAs) |
| `Keyboard & Typing/` | 107 | 28.5 | Typing, mechanical keys, pen/marker/chalk writing | Yes (walkthrough/chalk) |
| `Misc/` | 530 | 148.6 | Uncategorized clips — inspect before using | Audition first |
| `Money/` | 47 | 5.0 | Cash registers, coins, ROI & revenue reveals | Yes (finance/KPI) |
| `Paper & Foley/` | 281 | 89.9 | Paper slides/rips, film burns, tactile textures | Yes (editorial) |
| `Pop/` | 47 | 3.8 | Card reveals, chips, pills, nodes, callouts | Yes (SaaS core) |
| `Risers/` | 127 | 99.1 | Buildups & swells resolving into reveals/cuts | Yes (hooks/cuts) |
| `Transitions & Accents/` | 300 | 19.2 | Stingers, bells, sparkles, musical accents, percussion | Selective |
| `Ui Sound Effects/` | 1,984 | 72.0 | Premium UI open/enter, selects, notifications, chimes | Yes (SaaS core) |
| `Vehicles & Action/` | 161 | 20.2 | Pass-bys, action hits, sports, firearms | Context only |
| `Whooshes/` | 389 | 148.6 | Clean transitions, whip pans, slide-ins, camera moves | Yes (SaaS core) |

## Top Hand-Picked `curated-premium` Starter Palette (Always Audition First)

| Visual Event | Best Local Candidates |
|--------------|----------------------|
| UI Open / Modal / App Launch | `Ui Sound Effects/UI Premium Open.wav`, `Ui Sound Effects/Ui Open.wav`, `Pop/Sweet UI Open.wav` |
| Button Click / Cursor Action | `Ui Sound Effects/Ui Digital Click.wav`, `Ui Sound Effects/Ui Enter.wav`, `Clicks/High Click.wav`, `Clicks/mouse-click-198485.wav` |
| Card / Pill / Node Pop-In | `Pop/Premium And Smooth Pop.wav`, `Pop/Smooth Pop.wav`, `Pop/Slow And Smooth Pop.wav` |
| Smooth Scene Transition | `Whooshes/Smooth And Fast Whoosh.wav`, `Whooshes/Smooth Like A Butter Whoosh.wav`, `Whooshes/Cinematic Fast Whoosh.wav` |
| Deep Transition / Camera Move | `Whooshes/Cinematic Long Whoosh.wav`, `Whooshes/Cinematic Low Whoosh.wav`, `Whooshes/Whoosh Deep Short.wav` |
| Tension Buildup / Hook Lead-in | `Risers/Premium Riser.wav`, `Risers/Smooth Riser.wav` |
| Data / Counter / Telemetry | `Data Collect/Cinematic Data Collect 2.wav`, `Data Collect/Data Collect.wav`, `Whooshes/Data_Whoosh.wav` |
| Growth / Revenue / Pricing | `Money/Cinematic Money 1.wav`, `Money/Cinematic Money 2.wav` |
| Snapshot / Freeze Frame | `Camera Shutters/Smooth Cammera Shutter.wav`, `Camera Shutters/Camera Shutter.wav` |
| Subtle Mechanism / Process | `Gear/Smooth And Premium Gear.wav`, `Gear/Soft Gear 1.wav` |
| Digital Glitch Cut | `Ui Sound Effects/Ui Glitch Click.wav`, `Ui Sound Effects/Ui Glitch, Flicker, Text  (2).wav` |

## Querying the Catalog in Python

```python
import json
cat = json.load(open('SFX/SFX-CATALOG.json', encoding='utf-8'))
# Example: get all SaaS-safe UI & pop sounds
picks = [x for x in cat['items'] if not x['avoid_in_pro'] and x['category'] in ('Ui Sound Effects', 'Pop') and x['tier'] in ('curated-premium', 'saas-ui')]
for p in picks[:20]:
    print(p['tier'], '->', p['path'], '|', p['use_case'])
```

## Note on Large GitHub Repos

The organized `SFX/` library is **1859.3 MB**. For GitHub uploads, track audio files with **Git LFS** (see `.gitattributes`), or keep a curated subset in the repo and host the full pack as a Release archive.
