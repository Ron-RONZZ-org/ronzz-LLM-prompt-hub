### p5.js — the single rendering library

p5.js covers 2-D, WEBGL 3-D, `p5.Vector`, `translate`/`rotate`/`scale`, images and pixels, and `orbitControl()`. It removes the need to handroll projections, cameras and transforms.

- Pin **p5 1.11.10**: `https://cdn.jsdelivr.net/npm/p5@1.11.10/lib/p5.min.js` (jsdelivr is CSP-allowlisted). Do **not** use p5 2.x in the frame: at load it `fetch`es `translations/<lang>/extracted.json`, and `connect-src 'none'` blocks that, logging a CSP error. A local `Animation:Lib/p5.min.js` page is the fallback.
- One document, one `new p5(sketch)`, one state object, one `draw()`.
- 3-D: `createCanvas(w, h, WEBGL)` and `orbitControl()`. 2-D: the default renderer.
- Images: embed them as `data:` URIs (the frame allows only `data:` images). For a linear combination, compute the weighted sum **per pixel**; do not fake signed weights with opacity.
- Load assets before the first visible frame: `preload()` in p5 1.x, or load with native `Image`/`await` in an async `setup()` and guard `draw()` until ready.
- Use `noLoop()` + `redraw()` for drag/slider figures; `loop()` only for continuous motion. Respect `prefers-reduced-motion`: start still and let the reader press Play.
- Native `<button>`/`<input>` with a visible focus state and a key path, or p5 DOM controls with the same labels. No `alert`, storage, `fetch`, forms or popups.
- Set `pixelDensity(1)` and force the canvas to the container (`width: 100% !important; height: auto !important`) so p5's inline width cannot overflow the embed.
- Self-contained: minimise external resources beside those available on RonzzWikiBase.
