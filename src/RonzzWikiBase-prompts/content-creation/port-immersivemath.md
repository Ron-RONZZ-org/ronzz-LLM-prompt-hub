---
agent: interactive
---

## TASK: reimplement Immersive Math interactive(s) in RonzzWikiBase

Reimplement the interaction of an Immersive Linear Algebra figure
(https://immersivemath.com/ila/) as an original `Animation:` page. One figure
per page. The source is **proprietary** — reimplement it, never copy it.

## Inputs

- Source figure: {{source_url}} — required. If it is empty, stop and ask; do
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

{{include:RonzzWikiBase/drawing/animation-provenance}}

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

{{include:RonzzWikiBase/drawing/p5-sketch}}

{{include:RonzzWikiBase/drawing/animation-math}}

### Immersive Math-specific

- Never reuse the book's `O.png`, `E1.png`, `E2.png` or any other file; use own
  or licence-compatible assets.
- Worked example: `Animation:LinearAlgebra/Eigenfaces` (p5 1.11.10, synthetic
  48-face corpus, per-pixel `O + x1·E1 + x2·E2`).
- The book's control set is mostly Backward/Reset/Forward/Restart plus dragging;
  some figures add sliders.

## 3. Publish

{{include:RonzzWikiBase/drawing/animation-publish}}

## 4. Verify the live frame

{{include:RonzzWikiBase/drawing/animation-validate}}

## 5. Docs and delivery

- Update `Help:Contributing/animations` when you establish or change the p5.js
  policy, or add a reusable helper.
- If you add an `Animation:Lib` page or a porter, update `tools/AGENTS.md` and
  the porter docstring, and run the repo tests.
- A single page needs no code change: a reimplementation is a page edit.

## 6. Report back to user

{{include:RonzzWikiBase/drawing/animation-report}}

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
