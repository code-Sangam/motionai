# Premium SaaS Motion Graphics & Camera Angle Guide

Use this guide whenever building animations in `story.js` or compositing with `ffmpeg`. **Boring, flat, linear, slideshow-style motion graphics are forbidden.** Every video must feel like a flagship SaaS launch reel (Linear, Stripe, Vercel, Apple Keynote, Raycast).

## 1. Frame Rate & Smoothness Standard

- **Default frame rate: `60 FPS`** (16.67 ms per frame). Never ship choppy 24 FPS or low-frame-rate slideshow motion unless the user explicitly asks for a retro/hand-drawn frame-step look.
- Use **sub-pixel smooth interpolation** driven purely by continuous time `t` (never integer-stepped jumps).
- Every element gets a **minimum 3-phase lifecycle**: intentional entrance → living micro-motion / breathing hold → motivated exit or morph transition.
- **No static dead frames**: during holds, keep subtle alive motion (gentle camera push `1.00 → 1.04`, soft parallax drift on `BG/`, subtle ambient glow shift, cursor pulse, or floating depth offset).

## 2. Easing Curves (NEVER Use Linear!)

Replace all linear motion (`u`) with premium physics/easing functions:

```js
// SaaS signature expo-out (fast launch, silky long settle)
const easeSaaS = (u) => u === 1 ? 1 : 1 - Math.pow(2, -10 * Math.max(0, Math.min(1, u)));

// Cubic-bezier approximation (0.16, 1, 0.3, 1) — Apple / Linear feel
const easeOutQuint = (u) => 1 - Math.pow(1 - Math.max(0, Math.min(1, u)), 5);

// Smooth S-curve for camera moves & pan/dolly
const easeInOutQuart = (u) => {
  u = Math.max(0, Math.min(1, u));
  return u < 0.5 ? 8 * u * u * u * u : 1 - Math.pow(-2 * u + 2, 4) / 2;
};

// Damped spring (subtle overshoot, zero cheap wobble!)
const easeSpring = (u, damping = 12, freq = 14) => {
  u = Math.max(0, Math.min(1, u));
  return u === 1 ? 1 : 1 - Math.exp(-damping * u) * Math.cos(freq * u);
};
```

- **Avoid cheap effects**: no cheesy rainbow glows, no bouncy cartoon wobbles (unless style is explicitly `pop-info`), no spinning 360° text, no random glitch spam, no jarring hard fades from black.

## 3. Camera Angle & Perspective System

Build a reusable virtual camera in every `story.js` so scenes have **cinematic 3D depth and camera choreography** instead of flat 2D slides:

| Camera Move | Use Case | Implementation Pattern |
|-------------|----------|------------------------|
| **Slow Dolly Push-In** | Hero headline, key product stat, focus beat | Scale `1.00 → 1.06` over scene duration with `easeInOutQuart`, shifting `BG/` at `0.2×` parallax |
| **Camera Whip-Pan** | Energetic transition between ideas | Rapid horizontal translate with 2–3× directional motion blur ghost frames (0.28–0.40s) + synced whoosh SFX |
| **Zoom-Through Morph** | Diving into a UI card, button, or metric | Scale anchor card `1.0 → 6.5` while fading inside layer in, then settle next scene from `0.94 → 1.0` |
| **2.5D Perspective Tilt (`drawYaw` / isometric)** | SaaS dashboards, app windows, feature cards, logo showcases | Draw card into offscreen canvas, render horizontal/vertical foreshortened strips with subtle yaw (`±6° to ±14°`) that eases to `0°` or drifts smoothly (`±2.5°`) |
| **Tracked Focus Follow** | Tutorials, walkthroughs, multi-step UI | Camera smoothly pans & zooms (`1.2× → 1.55×`) to lead the cursor / active card, leaving dimmed background context |
| **Parallax Orbit Drift** | Logo groups, floating UI chips, layered metrics | Layer 0 `BG/` = `0.15×`, Layer 1 secondary cards = `0.5×`, Layer 2 hero card/object = `1.0×`, Layer 3 crisp badges/highlights = `1.25×` |
| **Punch Micro-Zoom** | Single decisive KPI lock or key hook impact | Subtle `1.00 → 1.035 → 1.00` snap (never excessive shaking!) paired with a tight impact SFX |

## 4. SaaS Visual Craft Checklist

- **Surface & Borders**: layered glass/elevated cards with `1px` crisp rim borders (`rgba(255,255,255,0.14)` on dark BGs, `rgba(13,15,20,0.08)` on light BGs), soft multi-pass drop shadows (`0 24px 64px rgba(0,0,0,0.28)` + `0 4px 12px rgba(0,0,0,0.12)`).
- **Masked Reveals**: reveal words and lines from behind invisible baseline clip masks (`ctx.clip()`) instead of generic opacity fades.
- **Staggered Choreography**: stagger related elements by `55–95 ms` so they cascade with rhythm, never all popping simultaneously like a PowerPoint slide.
- **Optical Alignment & Breathing Room**: respect 8% safe margins on all sides (`1080×1920` or `1920×1080`); generous negative space around hero elements.
- **Typography Discipline**: 2–3 complementary bundled font families per video (max 2 per scene), crisp hierarchy, tight headline tracking (`-0.02em` to `-0.03em`), high contrast against the `BG/` image.
- **Transitions Between Scenes**: vary purposefully between masked wipe, camera zoom-through, directional push with motion blur, and shared-element morph. Never repeat the same cheap wipe back-to-back.
- **Background Integration**: always composite over a selected background from `BG/` (see `BG/BG-CATALOG.md`), never an unstyled flat fill.

## 5. FFmpeg Polishing Filters (For High-FPS SaaS Finish)

When encoding or post-processing in `ffmpeg`:
- **Smooth 60 FPS encode**: `-r 60 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart`
- **Subtle anti-banding grain**: `-vf "noise=alls=3:allf=t+u"` (eliminates gradient banding on smooth `BG/` images!)
- **Crisp Lanczos upscaling** (when drawing at 1280×720 design space and exporting 1920×1080 or 3840×2160): `-vf "scale=1920:1080:flags=lanczos"`
- **Subtle directional motion blur / frame blending** (only if needed for ultra-fast camera pans): use rendered sub-frame ghosting in Canvas or `tblend=all_mode=average` sparingly — keep text sharp on holds!
- **Optional 30→60 fps optical interpolation** (only for supplied raw footage, never as a substitute for native 60fps canvas rendering): `minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`
