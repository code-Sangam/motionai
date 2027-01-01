# Faceless Editing Reference Video Analysis (`references/faceless-editing-videos/`)

The reference library is split between `faceless-editing-videos/` (three clips without a visible presenter) and `faced-reference-videos/` (three presenter-led clips). Filenames may not describe the visuals accurately; inspect the frames before using a clip as a style reference. The machine-readable metadata and generated contact sheets are in `qc_report/references/` after running `python scripts/inspect_references.py`.

Run `python scripts/inspect_references.py` when clips change, then review contact sheets for every video in both reference folders. The tool gathers metadata and sheets; visual interpretation is manual.

---

## Inspected Reference Video #1

- **File:** `references/faceless-editing-videos/video3.mp4`
- **Specs:** `17.89s` | `720×1280` (9:16 portrait) | `29.97 fps` (30000/1001, H.264) | `AAC 44.1 kHz stereo` | `1.26 MB` | `589 kbps`
- **Visual Type:** Clean editorial / educational SaaS motion graphics (light grid aesthetic — NOT actually nail design; filename is from the downloader).

## Faceless Editing Reference #2 — Kinetic Creator Explainer

- **File:** `references/faceless-editing-videos/video1.mp4`
- **Specs:** `17.87s` | `720×1280` (9:16 portrait) | `25 fps` | H.264 | AAC `44.1 kHz` stereo | `1.23 MB`.
- **Filename note:** The filename suggests nail-design content, but the contact sheet shows a creator-growth explainer: a light bulb, faceless suit figure, money case, value card, keyboard and social profile imagery.
- **Visual approach:** Alternates warm white layouts and near-black scenes. Large short phrases carry the story; red highlights mark key words. Conceptual cutouts and simple UI/profile cards illustrate abstract ideas without a presenter.
- **Motion and pacing:** Repeated text-led cuts, scale changes, blurred transitions and object reveals. Visuals are bold and high contrast, with a fast, social-video rhythm.
- **Useful for:** Faceless business, creator-economy and growth explainers. Keep the text concise and use one clear visual metaphor per beat.
- **Watch-outs:** Some frames crop or blur text and graphics during transitions. Preserve safe margins and let key copy settle before the next cut.

## Faceless Editing Reference #3 — Editorial Cooking Explainer

- **File:** `references/faceless-editing-videos/video2.mp4`
- **Specs:** `15.28s` | `714×1260` (near 9:16 portrait) | `60 fps` | H.264 | AAC `44.1 kHz` stereo | `1.77 MB`.
- **Filename note:** The visible content is a cooking metaphor/explainer, with pans, clocks, salt shakers, plated food and ingredient pots.
- **Visual approach:** Uses close object cutouts and staged kitchen still-life imagery with large editorial typography. White textured scenes alternate with deep green and black sections; teal and black type provide contrast.
- **Motion and pacing:** Words enter in short phrases, object groupings move or scale between scenes, and occasional dark frames provide a strong visual reset. The overall tempo is measured compared with the creator-growth reference.
- **Useful for:** Calm educational storytelling, recipe/process explainers and videos built around a recurring physical metaphor. Keep the object imagery tied to the sentence being shown.
- **Watch-outs:** The `714×1260` frame is slightly narrower than standard 9:16. Reframe deliberately instead of stretching it, and check contrast when type crosses textured backgrounds.

## Faceless Editing Takeaways Across the First Three References

| Decision | Reference pattern | Apply it this way |
|---|---|---|
| Story without a presenter | Text, props, diagrams and screen cards carry the explanation | Give each beat one visual subject and one short line of copy |
| Visual variety | Alternate close cutouts, typography-only frames, simple charts/cards and full-background scenes | Change composition when the idea changes; avoid random decoration |
| Readability | Large, high-contrast type with selective accent color | Keep text inside safe margins and hold it long enough to read |
| Scene rhythm | Short text-led beats with occasional quieter reset frames | Vary shot scale and density while keeping transitions motivated |
| Asset treatment | Isolated objects and clean illustrative imagery | Preserve aspect ratio, inspect edges, and avoid stretching portrait sources |

These clips are references for pacing and visual language, not factual sources. Verify any claims independently and do not copy their exact wording, graphics, or edit sequence.

## Presenter-Led Reference #4 — Product UI with Talking Head

- **File:** `references/faced-reference-videos/video1.mp4`
- **Specs:** `40.03s` | `720×1280` | `30 fps` | H.264 | AAC `44.1 kHz` stereo | `3.76 MB`.
- **Visible structure:** Presenter-led tutorial with repeated screen/UI examples, short caption phrases, and occasional full-screen graphic beats. The source title may not match the visible topic.
- **Useful patterns:** Keep the speaker in a stable lower frame while a single product screen or card occupies the upper area. Use full-screen typography briefly to mark a new point, then return to the speaker.
- **Watch-outs:** UI text becomes small in a vertical frame; crop to the relevant control and avoid showing a full dense interface.

## Presenter-Led Reference #5 — Purple Kinetic Type

- **File:** `references/faced-reference-videos/video2.mp4`
- **Specs:** `45.14s` | `720×1280` | `23.976 fps` | H.264 | AAC `44.1 kHz` stereo | `4.66 MB`.
- **Visible structure:** Presenter on a saturated purple set, with oversized condensed headline text behind him. It alternates with light lavender infographic cards and numbered points.
- **Useful patterns:** Tie a large background word to the current spoken idea, then use a light card for the list or explanation. Keep the presenter and captions readable against the bold backdrop.
- **Watch-outs:** The dense background lettering can compete with the speaker. Keep foreground text short and preserve clear contrast.

## Presenter-Led Reference #6 — Minimal Dark Explainer

- **File:** `references/faced-reference-videos/video3.mp4`
- **Specs:** `45.03s` | `720×1280` | `25 fps` | H.264 | AAC `44.1 kHz` stereo | `2.20 MB`.
- **Visible structure:** Presenter against a dark teal background with restrained lower-center captions. Simple white diagrams and labels interrupt the talking-head footage for explanation.
- **Useful patterns:** Keep the speaker framing consistent, use a quiet background, and reserve graphic inserts for concepts that benefit from a diagram.
- **Watch-outs:** Captions sit close to the lower torso and can become hard to read on dark clothing; use a small contrast panel or reposition them when needed.

## Choosing Between the Two Reference Groups

| Edit goal | Start with | Main pattern |
|---|---|---|
| Fully faceless short-form explainer | `faceless-editing-videos/` | Object metaphors, motion graphics, screen cards, and text-led beats |
| Presenter-led tutorial or commentary | `faced-reference-videos/` | Stable speaker framing with UI, kinetic type, or simple diagrams |

The folders are style references only. Select the group that matches the user's requested format, and do not treat any source clip's claims as verified facts.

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
