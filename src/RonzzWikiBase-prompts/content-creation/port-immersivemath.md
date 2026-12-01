## TASK: reimplement Immersive Math interactive(s) in RonzzWikiBase

Reimplement the interaction of an Immersive Linear Algebra figure
(https://immersivemath.com/ila/) as an original `Animation:` page. One figure
per page. The source is **proprietary** — reimplement it, never copy it.

## Inputs

- Source figure: {{source_url}} — required. If it is empty, stop and ask; do
  not guess a chapter, a figure, or the target name.
- Target page: `Animation:LinearAlgebra/<Figure>` (default: a short descriptive
  name in the reader's terms; the book's chapter number is not part of it).

## Before you start — LICENCE (non-negotiable)

Immersive Linear Algebra is © 2015–2020 Jacob Ström, Kalle Åström and Tomas
Akenine-Möller, with no open licence. Treat it as **all rights reserved**.

- Do **not** copy, scrape, mirror, translate or derive from its HTML, CSS,
  JavaScript (the `sam*` engine), captions, prose, equations-as-written or
  assets. A "port" here is an **independent reimplementation** of the
  mathematical idea, not a derivation.
- Ideas, mathematical methods and standard results are not copyrightable;
  implement them from the concept. Write your **own** captions and prose.
- Do **not** reproduce a chapter's selection, order or figure sequence.
- Attribute as a reference, not as a licence:
  "Interaction reimplemented from the concept illustrated in Immersive Linear
  Algebra (Ström, Åström, Akenine-Möller, 2015–2020); no source code, text or
  assets used."
- Images and other assets must be own work or a licence-compatible corpus
  (CC0, CC BY, CC BY-SA or CC BY-NC-SA — the wiki itself is CC BY-NC-SA 4.0).
  Record the corpus, its URL, licence and attribution, and keep any
  ShareAlike. Never reuse `O.png`, `E1.png`, `E2.png` or any other file from
  the book. For faces, prefer a clearly reusable licensed corpus and flag
  biometric/privacy concerns; a synthetic or non-face set is acceptable for
  the same linear-combination lesson.

## 1. Characterise the figure (no copying)

1. Open the figure and record a **behavioural spec only**: the object drawn,
   what the reader manipulates (drag handle, button, slider), what updates,
   the control set (the book mostly uses Backward/Reset/Forward/Restart plus
   dragging; some figures add sliders), and the viewport
   (`<canvas width height>`).
2. Do not download or reuse the page's scripts or assets. The spec is state,
   inputs and outputs — for example: "drag a point in (x1,x2); the right
   panel shows O + x1·E1 + x2·E2".

## 2. Author the p5.js sketch

p5.js is the single rendering library: 2-D, WEBGL 3-D, `p5.Vector`,
`translate`/`rotate`/`scale`, images and pixels, `orbitControl()`. It removes
the need to handroll projections, cameras and transforms.

- Pin p5 **1.11.10**:
  `https://cdn.jsdelivr.net/npm/p5@1.11.10/lib/p5.min.js` (jsdelivr is
  CSP-allowlisted). Do not use p5 2.x in this frame: at load it `fetch`es
  `translations/<lang>/extracted.json`, and the frame's `connect-src 'none'`
  blocks that, logging a CSP error. A local `Animation:Lib/p5.min.js` page is
  the fallback. Do not load a second graphics library.
- One document, one `new p5(sketch)`, one state object, one `draw()`.
- 3-D: `createCanvas(w, h, WEBGL)` and `orbitControl()`. 2-D: the default
  renderer.
- Image-composite figures: embed the images as `data:` URIs (the frame allows
  only `data:` images) and compute the weighted sum **per pixel** — do not
  fake signed weights with opacity.
- Load assets before the first visible frame: `preload()` in p5 1.x, or load
  with native `Image`/`await` in an async `setup()` and guard `draw()` until
  ready; the first frame must already be the complete still.
- Use `noLoop()` + `redraw()` for drag/slider figures; `loop()` only for
  continuous motion. Respect `prefers-reduced-motion`: start still and let the
  reader press Play.
- Native `<button>`/`<input>` with a visible focus state and a key path, or
  p5 DOM controls with the same labels. Do not use `alert`, storage, `fetch`,
  forms or popups.
- Self-contained: inline CSS/JS, system fonts, no external image, font or media.

## 3. Static checks before publishing

- A provenance comment names the book, the figure, the source URL, and says
  "independently reimplemented; no source code, text or assets used".
- The visible attribution and any asset licence notice are on the page.
- `<title>`, `<meta name="description">` and
  `<meta name="animation-viewport">` are present; the viewport matches the
  figure's `<canvas>`.
- No `http(s)://` image, font or media; no `fetch`, XHR, WebSocket, storage or
  forms. `data:` URIs only.
- p5 is pinned to 1.11.10; the page is below `Maxarticlesize`
  (`get-site-info`; 2 MiB).
- The recorded spec is implemented: every documented control changes the
  documented state.

## 4. Publish the draft first

Publish before the browser pass. The live frame carries the production CSP, so
it is the authoritative check; a local file has no CSP and can pass while the
live frame fails.

- `get-page` first; create with content model `text`; if it exists,
  `update-page(latestId=…)` instead of overwriting blind.
- For a page near 2 MiB, create the head then `update-page(operation="append")`
  in chunks, or script `action=edit` with `contentmodel=text&createonly=1`,
  reading the bot password from
  `~/.config/mediawiki-mcp/ronzz-wikibase.json`. Never print or paste the
  secret, and never put a large body inline in a tool call.
- Use the final title directly; the `Animation:` namespace is noindex and not
  searchable, so a brief broken draft is acceptable.

## 5. Verify the live frame (one browser pass, cached Chromium)

Reuse the installed browser. **Never run `npx playwright install` when there is
a cached version.** Inspect what is cached with `npx playwright install --list`
(or `ls ~/.cache/ms-playwright`), and use the `playwright` node module already
on the machine — run the script from a directory whose `node_modules` resolves
it (`node -e "require.resolve('playwright')"` tells you). Write a throwaway
script under `~/tmp/` (not in any repo) that:

- `page.goto("https://wikibase.ronzz.org/wiki/Special:AnimationFrame/<subpage>")`;
- fails on any `pageerror` or `console` message of type `error`, including a
  CSP violation;
- asserts `window.p5` is defined, the canvas is non-zero, and each `data:`
  image actually loaded (draw it once and read a pixel — not an `<img>`
  `naturalWidth`);
- drives the real UI: drag the handle, press Backward/Reset/Forward, move a
  slider; asserts the resulting state via `browser_evaluate`, not a screenshot
  alone;
- sets `prefers-reduced-motion` and confirms a readable still;
- checks the embed: `{{#animation:<subpage>}}` must carry
  `sandbox="allow-scripts"`, a revision-pinned `src`, and an aspect-ratio.

After a fix, `get-page` → `update-page(latestId=…)`, then re-run against the
new `?rev=` URL. One browser pass per iteration; use the static checks for
everything else.

## 6. Docs and delivery

- Update `Help:Contributing/animations` when you establish or change the p5.js
  policy, or add a reusable helper.
- If you add an `Animation:Lib` page or a porter, update `tools/AGENTS.md` and
  the porter docstring, and run the repo tests.
- A single page needs no code change: a reimplementation is a page edit.

## 7. Report back to user

- Any remarks worth mentioning to user (engine choice, asset corpus, any
  figure you deliberately did not port).
- At END of response, in a table:
  - Figure: page(s) url
  - Embed codes: {{#animation:<subpage>}}
  - Licence/asset note

## Example:

https://wikibase.ronzz.org/wiki/Special:AnimationFrame/LinearAlgebra/Eigenfaces

(The first working reimplementation: p5.js 1.11.10, synthetic 48-face corpus,
`{{#animation:LinearAlgebra/Eigenfaces}}`.)

## Required tools

- shell
- Playwright access
- media-wiki MCP tools

STOP and signal to user if tools missing and no sound alternatives found or missing source URL.

## Source URL
