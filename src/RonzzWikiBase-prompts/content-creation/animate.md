## TASK: create an Animation: page from a sketch

Turn a sketch into one self-contained, interactive `Animation:` page on
RonzzWikiBase. One animation per page. The sketch is the source of truth; do not
invent parts, labels or motion it does not imply.

## Inputs

- Sketch: {{sketch}} — an attached image or a written sketch. Required. If it is
  empty, stop and ask.
- Goal: {{animation_goal}} — what should move, or what the reader manipulates.
  Optional; infer it only when the sketch makes it unambiguous.
- Target page: `Animation:<Topic>/<Name>` (default: a short descriptive name
  from the sketch's subject).

## Before you start — PROVENANCE

{{include:RonzzWikiBase/drawing/animation-provenance}}

## Read the sketch

1. Identify the parts, their labels, the start and end state, the intended
   motion or interaction, the control set, and the viewport (the sketch's
   aspect ratio).
2. Write a one-paragraph spec: state, inputs, outputs. Ask **one** question only
   when a detail is genuinely ambiguous (what moves, what the reader changes,
   what the endpoints are); otherwise choose sensible defaults and state them.
3. If the sketch is an image you cannot see, ask for a written description or
   the file path. Do not guess its contents.

## Choose the mechanism

This command builds an interactive `Animation:` page. If the sketch is **only
motion** — build-up, draw-on, a motion path, a loop, a camera pan — and needs no
reader input, it belongs to the **Veramiko Animator** model's SVG path
(`render_animation`/`save_animation`, `[[File:…]]`), not to this page command. A
figure that only loops is Animator work; a figure that responds to drag, click,
keyboard or a control is this command's work.

| The sketch is | Use |
|---|---|
| 2-D, a few shapes, drag/slider/step-through | plain SVG/Canvas, no library |
| 2-D with many elements, images or particles | p5.js (see P5.JS SKETCH) |
| 3-D scene, camera orbit, vectors | p5.js `WEBGL` + `orbitControl()` |
| a data plot | not this command: Veramiko Plotter |
| a UML/text diagram | not this command: Veramiko PlantUML |

Do not pull a library for a 2-D figure that SVG/Canvas handles. p5 earns its
weight for images, particles, 3-D and pixel work.

## Author the page

For a plain SVG/Canvas figure, skip the p5 section below and use the model's
interactive recipes (pointer events, one state object, one render function).
When p5 is the chosen renderer:

{{include:RonzzWikiBase/drawing/p5-sketch}}

- Start from a still that already reads correctly, then add one interaction at a
  time. One state object, one render function, one place where the state
  changes.
- Every pointer action has a keyboard path; every control is a real `<button>`,
  `<input>` or `<select>`. Number or label the steps the sketch implies; do not
  invent a control that changes nothing.
- Keep the page under 200 KB (hard ceiling 2 MiB); reduce geometry, not
  correctness.

## Publish

{{include:RonzzWikiBase/drawing/animation-publish}}

## Validate

{{include:RonzzWikiBase/drawing/animation-validate}}

## Report

{{include:RonzzWikiBase/drawing/animation-report}}

## Required tools

- shell
- Playwright access
- media-wiki MCP tools

STOP and signal to user if tools missing and no sound alternatives found, or the
sketch is empty.

## Sketch / target

{{sketch}}
