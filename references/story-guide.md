# Writing `story.js`

`story.js` describes the graphics for one edit. A configured renderer must load the chosen style's `styles/<style>/base.js`, the story file, and the engine page. The bundled skill includes style engines and browser-player hooks, but no complete Python script that encodes a finished MP4.

## Edit contract

```js
var EDIT = {
  D: 30,
  SPANS: [[0.5, 6], [7, 15]],
  draw(ctx, t) {
    // Draw a deterministic frame from time t.
  },
  score(k) {
    // Leave silent when recorded SFX are mixed later with ffmpeg.
  },
};
```

- `D` is the timeline duration in seconds.
- `SPANS` marks intervals when the renderer should draw graphics. Use the actual render setup's expected behavior for footage outside those intervals.
- Every frame should be a pure function of `t`; do not use `Math.random` for render-time choices.
- Most style engines use a `1280 × 720` design space. Pop Info uses a smaller internal design space and scales it in its own compositor. Follow the selected style's documentation.
- Reuse the style's helpers and declare global names such as `TL`, `CUTS`, and `SCENES` carefully to avoid collisions with `base.js`.
- Keep frame work efficient. Cache static layers instead of rebuilding them on every frame.

## Building scenes

Use the selected style's `style.md` and `base.js` as the source of truth for helpers and coordinates. Divide the script into understandable beats, set their timing from the edit, and keep captions readable in the chosen aspect ratio. Use the faceless or presenter-led reference group that matches the user's requested format.

## Audio and rendering

Do not use the procedural demo sound kit as the primary SFX track. Build a separate `sfx-cues.json` from the same timeline and mix local recordings with `scripts/mix_sfx_ffmpeg.py` after a silent render exists. To retain a source video's audio, pass `--preserve-video-audio` with `--video`.

Use a configured renderer to render the frames and encode the silent video. There is no bundled `scripts/render.py`; do not claim a video was rendered unless the actual renderer created it. Inspect real final output with `scripts/inspect_video.py` and review its contact sheet manually.
