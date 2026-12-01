## TASK: create Animation: page(s)

Create self-contained, interactive `Animation:`s page on
RonzzWikiBase. One animation per page. 

- Target page: `Animation:<Topic>/<Name>` (default: a short descriptive name)

## Before you start — PROVENANCE

{{include:RonzzWikiBase/drawing/animation-provenance}}

## Choose the mechanism

| The request is | Use |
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
- Keep the page small when possible (< 2 MiB);

{{include:RonzzWikiBase/drawing/animation-math}}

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
request is empty.

## Request / target

Stop and ask when the request is ambiguous

{{idea}}
