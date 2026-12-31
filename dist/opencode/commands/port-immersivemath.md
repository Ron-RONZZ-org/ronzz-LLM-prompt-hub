---
description: port immersivemath
agent: interactive
---

## TASK: reimplement Immersive Math interactive(s) in Libre Science

Reimplement the interaction of an Immersive Linear Algebra figure
(https://immersivemath.com/ila/) as an original `Animation:` page. One figure
per page. The source is **proprietary** — reimplement it, never copy it.

## Inputs

- Source figure: $ARGUMENTS — required. If it is empty, stop and ask; do
  not guess a chapter, a figure, or the target name.
- Target page: `Animation:LinearAlgebra/<Figure>` (default: a short descriptive
  name in the reader's terms; the book's chapter number is not part of it).

## Before you start — PROVENANCE

Immersive Linear Algebra is © 2015–2020 Jacob Ström, Kalle Åström and Tomas
Akenine-Möller, with no open licence — the **incompatible/proprietary** source
class: reimplement the idea, never copy or derive.

Suggested credit: "Interaction reimplemented from the concept illustrated in
Immersive Linear Algebra (Ström, Åström, Akenine-Möller, 2015–2020); no source
code, text or assets used."

### Sources

- Ideally, do NOT build from blank: look online for animations you can port directly 1st
- If none, look for inspirations that you can derive/be inspired
- Build from sketch as last resort

| Source | Rule |
|---|---|
| Licence-compatible source (e.g. CC BY-NC-SA 4.0, the wiki's licence) | A port is a **derivation**. Record the source and its licence in the item facts (`source`/`sourceUrl`/`license`); the result stays under the same or a compatible licence. |
| Incompatible / proprietary (all rights reserved) | Do **not** copy everything, **reimplement the idea better independently**, and record the original as an inspiration (`sourceUrl` + `author` note) in the item. |
| Your own original figure (including one built from a request) | **Own work**. No third-party licence; use `Q613` (CC BY-NC-SA 4.0) for a file upload. |

### Provenance

- Record provenance through the MCP item facts (`author`, `source`, `sourceUrl`, `year`, `license`), not in the document.
  - when we made significant modifications, our names come before original authors in `author`. Use "Additional license information" to explain the derivative-original relationship.
- **Do not hand-write a provenance comment or a visible authorship/licence line**: the wiki injects the authorship line in-frame and the provenance comment into `action=raw` output from those facts.

### Assets

- Assets must be own work or from a licence-compatible corpus (public domain, CC0, CC BY, CC BY-NC or CC BY-NC-SA). Record the corpus, its URL, licence and attribution; keep any ShareAlike. ShareAlike licences incompatible with the wiki's licence (e.g. CC BY-SA) are not compatible.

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
- Self-contained: minimise external resources beside those available on Libre Science.

### Math content — MathML, no maths library

Every variable, number and formula in the page's HTML text should be authored via **MathML** for readability

- Signs: use U+2212 `−` inside `<mn>`/`<mo>`, never ASCII `-`; a signed value
  keeps its sign inside the number, `<mn>+0.50</mn>`.
- No manual spaces inside `<math>`; the renderer adds operator spacing.

#### Caveat

MathML only works in HTML text.

#### Access and tests

- MathML is exposed to screen readers; keep a plain-text equivalent in
  `aria-label` or the visually hidden status line for anything that exists only
  on the canvas.
- `textContent` of `<math>` concatenates without spaces (`n=5`, `r=+0.29`): test
  with `/^n=5$/` and map U+2212 to `-` before parsing a number.
- Assert the markup is present (`querySelectorAll(".stat-val math").length`), not
  the rendered size.
- Current Chrome (109+), Firefox and Safari (16.4+) render MathML; older
  browsers fall back to plain inline text, so the markup must read correctly
  without the typesetting.

### Immersive Math-specific

- Never reuse the book's `O.png`, `E1.png`, `E2.png` or any other file; use own
  or licence-compatible assets.
- Worked example: `Animation:LinearAlgebra/Eigenfaces` (p5 1.11.10, synthetic
  48-face corpus, per-pixel `O + x1·E1 + x2·E2`).
- The book's control set is mostly Backward/Reset/Forward/Restart plus dragging;
  some figures add sliders.

## 3. Publish

### Static checks before publishing

- Provenance and attribution are present (see the source class).
- The page is a complete HTML document: `<!DOCTYPE html>`, `<html lang="…">`, `<head><meta charset="utf-8">`, one `<title>`, one `<meta name="description">`, one `<meta name="animation-viewport" content="WxH">` that matches the figure.
- Inline CSS/JS; images as `data:` URIs; no `http(s)://` image, font or media; no `fetch`, XHR, WebSocket, storage, forms, popups or top navigation.
- If a library is used, it is pinned to one version from the allowlisted CDN (`https://cdn.jsdelivr.net` or `https://cdnjs.cloudflare.com`); p5 pages use 1.11.10. Do not load a second graphics library.
- The file is below `Maxarticlesize` (`get-site-info`; 2 MiB). Prefer under 200 KB; a large inlined-asset page may exceed it.
- Every documented control changes the documented state; the first frame reads as a complete still.
- Publish from the draft file with `sourcePath="<writer-visible path>"` (opencode: `/veramiko/<session-id>/index.html`, the writer's view of your `/tmp/veramiko/<session-id>/`); the response echoes `contentSha256` / `contentBytes`, matching the SHA-256 of the file with trailing whitespace stripped — the wiki trims it on save.

### Browser pass on the sandbox

The live frame carries the production CSP, so it is the authoritative check; a local file has no CSP and can pass while the live frame fails. Do the browser pass on the sandbox draft, not the final page.

- `get-page` first; create with content model `text`; if it exists, edit your local draft file and `update-page(sourcePath=…, latestId=…)` instead of overwriting blind.
- Large page: keep the complete draft in one local file and upload it with `sourcePath`; create the head then `update-page(operation="append")` in chunks only when no writer-visible draft file is available. Never put a large body inline in a tool call.
- Use `Animation:Sandbox/<Name>` for the draft, the browser pass, and the user-approval preview. Publish to the final `Animation:<Topic>/<Name>` only after explicit user approval; noindex is not a substitute for approval.
- `Animation:Lib/<name>.js` is the shared-library page; reference it by absolute wiki URL, not a relative path.

## 4. Verify the live frame

### One browser pass, cached Chromium

Reuse the installed browser. **Never run `npx playwright install` when there is a cached version.** Inspect what is cached with `npx playwright install --list` (or `ls ~/.cache/ms-playwright`), and use the `playwright` node module already on the machine — run the script from a directory whose `node_modules` resolves it (`node -e "require.resolve('playwright')"` tells you). Write a throwaway script under `/tmp/` (not in any repo).

### What the script must do

- `page.goto("https://librescience.org/wiki/Special:AnimationFrame/<subpage>")`.
- Fail on any `pageerror` or `console` message of type `error`, including a CSP violation.
- Fail on any failed request; the only allowed requests are the document and the pinned library from the allowlisted CDN.
- Assert the runtime the page actually uses: `window.p5` when present, a non-zero canvas/SVG, and every asset decoded — a canvas/p5 image by drawing it once and reading a pixel, an `<img>` by `naturalWidth > 0`.
- Drive the real UI: drag, click, keyboard, sliders, step buttons. Assert the resulting state via `tools["playwright"]["browser_evaluate"]`, not a screenshot alone.
- Set `prefers-reduced-motion` and confirm a readable still.
- Check the embed: `{{#animation:<subpage>}}` must carry `sandbox="allow-scripts"`, a revision-pinned `src`, and an aspect-ratio that fits the content.

### Iterate

After a fix, `get-page` → `update-page(latestId=…)`, then re-run against the new `?rev=` URL. One browser pass per iteration; use the static checks for everything else. Do **not** start a local HTTP server or rely on a local-file smoke test — it skips the CSP that matters. Report what you ran: console clean, network clean, interaction state changed, embed checked.

## 5. Docs and delivery

- Update `Help:Contributing/animations` when you establish or change the p5.js
  policy, or add a reusable helper.
- If you add an `Animation:Lib` page or a porter, update `tools/AGENTS.md` and
  the porter docstring, and run the repo tests.
- A single page needs no code change: a reimplementation is a page edit.

## 6. Report back to user

### Report table

Report back with a table and no essay:

| Animation / figure | Page or file | Embed / link | Licence / provenance |
|---|---|---|---|
| … | `Animation:…` | `{{#animation:…}}` | own work / CC BY-NC-SA / … |

Add one short remark for anything worth flagging: the mechanism chosen, the asset corpus, a figure you deliberately did not port, or a validation you could not run...

## Example:

https://librescience.org/wiki/Special:AnimationFrame/LinearAlgebra/Eigenfaces

(The first working reimplementation: p5.js 1.11.10, synthetic 48-face corpus,
`{{#animation:LinearAlgebra/Eigenfaces}}`.)

## Required tools

- shell
- Playwright access
- media-wiki MCP tools

STOP and signal to user if tools missing and no sound alternatives found or missing source URL.

## Source URL
