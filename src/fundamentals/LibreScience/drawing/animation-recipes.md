## RECIPES — motion

Start from a still that already reads correctly, then add motion. One track is one animated
property group on one node; `{{tool:svg-mcp:add_animation}}` writes the stylesheet and the binding for you.

### 1. Draw-on (a line, arrow or outline appears)

```text
add_animation(targets="outline", dash="auto", duration="1.2s", easing="ease-in-out")
```

The stroke length is measured at emission and re-measured whenever the path changes, so the
draw-on stays honest after an edit. The target must be a `<path>`.

### 2. Staggered entrance (fade + slide)

```text
add_animation(
  targets=["panel-1", "panel-2", "panel-3"],
  keyframes=[
    {"offset": "from", "properties": {"opacity": "0", "transform": "translate(0, 16px)"}},
    {"offset": "to",   "properties": {"opacity": "1", "transform": "translate(0, 0)"}},
  ],
  duration="0.9s", easing="ease-out", fill="both", stagger=0.12)
```

### 3. Build-up (a diagram assembles in reading order)

One call per group, delays following the reading order: axes → labels → data → annotation.
Do not animate more than one thing at a time unless the elements are genuinely parallel.

### 4. Motion path (orbits, mechanisms, guided movement)

CSS cannot follow an arbitrary path; use SMIL:

```text
add_smil_animation(target="ball", kind="animateMotion",
                   path="M 320 220 C 420 120, 520 320, 620 220",
                   dur="4s", repeat_count="indefinite", rotate="auto")
```

Frames sample `animateMotion` along the path's arc length, so the filmstrip shows the real
positions. `calc_mode="paced"` (the default for `animateMotion`) gives constant arc-length speed;
`calc_mode="linear"` with `key_times="0;0.4;0.7;1"` and `key_points="0;0.2;0.4;1"` (both
semicolon-separated) lands the marker on chosen path fractions at chosen times; `calc_mode="discrete"`
holds each state until the next `key_time` (a hard step, useful for a moving reference frame).
All three are sampled by `{{tool:svg-mcp:render_filmstrip}}`, so the strip shows what the browser plays.
Keyframe colours may name theme tokens (`fill: "series-2"`, `stroke: "ink"`).

### 5. Attention pulse (one element, repeated)

```text
add_animation(
  targets="x", duration="1.6s", easing="ease-in-out",
  iterations="infinite", direction="alternate", transform_origin="center",
  keyframes=[{"offset": "from", "properties": {"transform": "scale(1)"}},
             {"offset": "to",   "properties": {"transform": "scale(1.08)"}}])
```

### 6. Seamless loop (float, rotate, breathe)

`linear` for continuous rotation or travel, `ease-in-out` for a back-and-forth. A one-way loop
must close — the last frame equals the first — and `{{tool:svg-mcp:audit_document}}` warns when it does not
(`motion-loop-jump`). `direction="alternate"` closes automatically.

Two different loops, two different settings:

| loop | setting |
|---|---|
| pulse, float, morph A→B→A (reverses) | `direction="alternate"` |
| continuous spin / phase dial / orbit | `direction="normal"`, `easing="linear"`, `rotate(0deg)` → `rotate(360deg)` |

A full turn is closed: 360° ≡ 0°, and the audit compares rotation angles modulo 360°, so a
0→360° spin does **not** raise `motion-loop-jump`. **Never put `alternate` on a spin** — it winds
up then unwinds, which reads as a bounce.

### 7. Bars, gauges and dials — scale or rotate from the anchor

CSS `scaleY` / `scaleX` / `rotate` act about `transform_origin`, which defaults to the node's
bounding-box centre. A bar scaled about its centre drifts off its baseline, and a needle should
turn about the dial's centre. Set the anchor explicitly:

```text
add_animation(targets="bar1", duration="2.4s", direction="alternate", easing="ease-in-out",
              transform_origin=[bar_center_x, baseline_y],
              keyframes=[{"offset": "from", "properties": {"transform": "scaleY(1)"}},
                         {"offset": "to",   "properties": {"transform": "scaleY(0.6)"}}])
```

For a vertical bar use `[x_center, baseline_y]`; for a horizontal gauge use `[left_x, y_center]`;
for a dial use its centre `[cx, cy]`. Passing `transform_origin` is enough: svg-mcp writes
`transform-box:view-box` and `transform-origin:<x>px <y>px` into every keyframe stop, resolved for
`"center"` exactly as the filmstrip sampler resolves it. (Hand-writing `transform-origin` in a
keyframe overrides the track's origin.) `{{tool:svg-mcp:audit_document}}` warns `motion-scale-origin` when
a `<rect>` scales about its centre, and raises the error `motion-css-origin` if the emitted
`@keyframes` ever name no origin for a rotate/scale/skew track — the filmstrip bakes from the
track metadata and cannot see a missing CSS origin itself.

### 8. Camera pan / zoom (large scene, small viewport)

Animate one group's transform; keep the travel small (a 5–10 % push reads as production value,
a full sweep reads as a slide deck) and clip the canvas.

### Timing and easing

| Motion | Duration | Easing |
|---|---|---|
| entrance / reveal | 0.6–1.0 s | `ease-out` |
| draw-on | 0.8–1.5 s | `ease-in-out` |
| back-and-forth loop | 1.2–2.4 s per direction | `ease-in-out` |
| continuous rotation / travel | 3–8 s per cycle | `linear` |
| stagger between siblings | 0.1–0.15 s | — |

Keep the whole piece 4–8 s. A figure that runs longer than the reader's patience is a video,
not a figure.

### Checklist before `{{tool:svg-mcp:export_svg}}`

- The first frame reads as a complete still (print, thumbnail, reduced-motion fallback).
- The last frame of a one-way loop equals the first.
- Text does not move while it is being read; move the frame, not the labels.
- No sampled frame has an element half off the canvas (`motion-off-canvas`).
- `{{tool:svg-mcp:render_filmstrip}}` was looked at, not just `{{tool:svg-mcp:render_document}}`.
- Bars/gauges scale from their baseline/edge (`motion-scale-origin` absent); the first and last
  frames sit on the same axis.
- A continuous spin is `direction="normal"`, `linear`, `rotate(0deg)` → `rotate(360deg)`;
  `alternate` is only for back-and-forth motion.
- The emitted `@keyframes` carry `transform-origin` for every rotate/scale/skew track
  (`motion-css-origin` absent) — no need to hand-write it into the keyframes.
- A deformation animation keeps the dashed ghost on the original pose and animates the solid shape — the dash never moves; caption and description agree (DEFORMATION FIGURES).
- Loads end ON the member: use `{{tool:svg-mcp:add_loads}}` (its tips are intersected with the target's surface); re-issue it when the member's geometry changes so the arrows follow.
- `{{tool:svg-mcp:audit_document}}` reports no error; `motion-many` is advisory for one coherent state
  (reduce >4 unrelated tracks), and any warning you keep is stated in the report.
