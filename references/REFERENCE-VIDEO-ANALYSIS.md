# Reference Video Analysis (`references/Referances_video/`)

Every AI running **`motionai`** MUST inspect both:
1. **ALL folders in the entire skill** (`BG/`, `SFX/`, `styles/`, `fonts/`, `engine/`, `references/`, `references/Referances_video/`, `scripts/`, `workflows/`, `server/`) — never just one folder.
2. **Every video inside `references/Referances_video/`** (re-run `python scripts/inspect_references.py` whenever new videos are added!).

---

## Inspected Reference Video #1

- **File:** `references/Referances_video/From Klickpin.com- Save Modern nail design inspiration that help you create a beautiful result without overspending for your next Pinterest save-p.mp4`
- **Specs:** `17.89s` | `720×1280` (9:16 portrait) | `29.97 fps` (30000/1001, H.264) | `AAC 44.1 kHz stereo` | `1.26 MB` | `589 kbps`
- **Visual Type:** Clean editorial / educational SaaS motion graphics (light grid aesthetic — NOT actually nail design; filename is from the downloader).

### Scene-by-Scene Breakdown (What Makes It Work)

| Time Window | Visual Composition & Elements | Motion / Camera / Technique | Recommended `SFX/` Pairing |
|-------------|-------------------------------|-----------------------------|----------------------------|
| **0.0s – 2.2s (Hook)** | Crisp white grid surface; bold dark-blue rounded pill card `"Did You Know?"` with glossy floating 3D accent sphere on top-right; transitions into `"research"` word with sweeping curved ribbon arc | Quick pop-in card + rapid horizontal **motion-blur whip transition** into next beat | `Risers/Smooth Riser.wav` → `Ui Sound Effects/UI Premium Open.wav` → `Whooshes/Smooth And Fast Whoosh.wav` |
| **2.2s – 7.5s (Hero Fact + Counter)** | Background-removed realistic 3D **brain cutout** centered inside a **dashed circular orbit ring** with soft contact shadow; glowing amber counter (`24,473 → 35,000`); serif italic tagline (`Your Brain Makes over` / `decisions every single day`) | Dashed ring self-draws around hero cutout; smooth **rolling numeric counter** with soft outer glow; staggered word-by-word reveal | `Pop/Premium And Smooth Pop.wav` + subtle `Data Collect/Data Collect.wav` tick + soft lock hit |
| **7.5s – 11.2s (Concept Beat)** | Mixed editorial headline (`When you learn Structured` in italic serif + giant bold sans `Problem Solving` + `Methods,`); sharp purple 4-point star top-right; flat purple puzzle-piece icon lower-right | Directional **horizontal motion blur** as bold words slam into clarity; soft **depth-of-field parallax stars** framing corners | `Whooshes/Smooth Like A Butter Whoosh.wav` + crisp `Pop/Smooth Pop.wav` |
| **11.2s – 14.5s (Data Chart + Badges)** | Headline `"Your decisions become"`; 4 colorful vertical gradient **bar charts** + **jagged upward trend arrow**; 3 stacked labels (`Faster`, `Sharper`, `Effective`) inside **dashed design-tool bounding boxes** with tiny corner anchor squares | Bars grow upward sequentially; trend line draws peak-to-peak with arrow tip; bounding-box tags cascade cleanly in order | Subtle `Data Collect/` ticks on bars + light `Clicks/High Click.wav` / `Pop/` per tag |
| **14.5s – 17.9s (Payoff / CTA)** | Diagonal sweeping ribbons with soft purple corner stars (foreground star blurred for camera depth!); `"Smart decisions aren't Luck"` → `"they're Trained SKILLS"` + **2.5D tilted bullseye target** with flying **arrow landing** right on center | Foreground/background **DoF blur parallax** transition; clean 2.5D perspective target tilt + crisp arrow impact payoff | `Whooshes/Cinematic Fast Whoosh.wav` + tight impact click/thud when arrow hits bullseye |

### Reusable Style DNA to Apply in `motionai` Videos

1. **Light Editorial Grid Surface:** Pair with `BG/Background_Image_2.jpg` or `BG/Background_Image_1.jpg` (subtle grid + soft corner arcs + faint vignette).
2. **Bold Sans + Italic Serif Contrast:** Combine a crisp bold grotesque (`Inter Tight` / `Archivo` / `Anton`) for anchor nouns (`Problem Solving`, `SKILLS`) with an editorial italic serif (`Instrument Serif italic` / `Fraunces`) for narrative words.
3. **Cutout Hero Inside Geometric Frame:** Place background-removed internet images (`scripts/filter_image.py`) inside dashed circular rings, subtle glass cards, or soft drop-shadow stages — never bare rectangular photos.
4. **Glowing Accent Rolling Counter:** Drive key metrics with smooth eased roll-ups (`24,473 → 35,000`) and a restrained warm glow.
5. **Design-Tool Bounding-Box Callouts:** Highlight 2–3 key qualities (`Faster`, `Sharper`, `Effective`) using subtle dashed rectangles with tiny corner anchor handles.
6. **Layered Depth Accents:** Use 2–3 subtle geometric accent shapes (4-point stars, ribbons, orbs) with **foreground blur vs sharp midground** to sell true camera depth.
7. **Sequential Chart + Trend Arrow:** Animate gradient bars rising one-by-one, followed by a line/arrow path connecting peaks.
8. **Upgrades Over the Reference (Mandatory in `motionai`):**
   - Upgrade frame rate from `29.97 fps` → **`60 FPS`** for liquid-smooth motion.
   - Export at full **`1080×1920`** (or `1920×1080` for landscape) instead of `720×1280`.
   - Use **real `SFX/` files mixed with `ffmpeg`** (`-14 LUFS`, crisp sync, zero voiceover).
   - Use **`BG/` folder backgrounds** cleanly (no stretching) and keep **zero spelling/casing glitches** or abrupt crop cuts (note the reference's opening frame slightly clips `"Did Yo[u]"` during zoom — keep safe margins inside 8%!).
