## RECIPES — motion

Start from a still that already reads correctly, then add motion. A scene is one `canvas`, a few `elements`, and a list of CSS `animations`; an element joins an animation with `cssClass` equal to the animation name.

### 1. Draw-on (a line, arrow, or outline appears)

Stroke the path, give it `strokeDasharray` and `strokeDashoffset` equal to its length, then animate the offset to 0. Trace the path in code to measure its length; do not guess.

```json
{ "type": "path", "cssClass": "draw", "d": "M 80 200 H 520",
  "stroke": "#1f4e79", "strokeWidth": 3,
  "strokeDasharray": "440", "strokeDashoffset": "440" }
```
```json
{ "name": "draw", "duration": "1.2s", "iterationCount": "1", "fillMode": "forwards",
  "keyframes": [
    { "offset": "from", "properties": { "strokeDashoffset": "440" } },
    { "offset": "to",   "properties": { "strokeDashoffset": "0" } }
  ] }
```

### 2. Staggered entrance (fade + slide)

One animation per element, or one animation with per-element delays. Entrances read best with `ease-out`, 0.6–1.0 s, 100–150 ms apart.

```json
{ "name": "fade-up", "duration": "0.9s", "iterationCount": "1", "fillMode": "both", "delay": "0.3s",
  "keyframes": [
    { "offset": "from", "properties": { "opacity": "0", "transform": "translateY(16px)" } },
    { "offset": "to",   "properties": { "opacity": "1", "transform": "translateY(0)" } }
  ] }
```
Set `transformBox: "fill-box"` on the element when the transform should be relative to it.

### 3. Build-up (a diagram assembles in reading order)

Give each group its own `fade-up` variant with a delay that follows the reading order: axes → labels → data → annotation. `output: {frames: 8}` shows whether the order reads. Do not animate more than one thing at a time unless the elements are genuinely parallel.

### 4. Motion path (orbits, mechanisms, guided movement)

CSS cannot follow an arbitrary path; use SMIL `animateMotion`. The filmstrip does not sample SMIL, so check the endpoints with `preview_animation_frame` at t=0 and rely on the path definition for the intermediate states.

```json
{ "type": "circle", "cx": 0, "cy": 0, "r": 10, "fill": "#b45309",
  "smilAnimations": [
    { "kind": "animateMotion", "path": "M 320 220 C 420 120, 520 320, 620 220", "dur": "4s",
      "repeatCount": "indefinite", "rotate": "auto" }
  ] }
```

### 5. Attention pulse (one element, repeated)

Two keyframes, `alternate`, 1.2–2 s. Scale about the element's own centre.

```json
{ "name": "pulse", "duration": "1.6s", "iterationCount": "indefinite", "direction": "alternate",
  "keyframes": [
    { "offset": "from", "properties": { "transform": "scale(1)" } },
    { "offset": "to",   "properties": { "transform": "scale(1.08)" } }
  ] }
```
Element: `transformBox: "fill-box"`, `transformOrigin: "center"`.

### 6. Seamless loop (float, rotate, breathe)

`linear` for continuous rotation or travel; `ease-in-out` for a back-and-forth loop. A loop must close: the last frame equals the first. `frames` makes a jump obvious.

### 7. Camera pan / zoom (large scene, small viewport)

Put the scene in one `group` with `clipPath` on the canvas, then animate the group's transform. Keep the travel small: a 5–10 % push reads as production value; a full sweep reads as a slide deck.

### Timing and easing

| Motion | Duration | Easing |
|---|---|---|
| entrance / reveal | 0.6–1.0 s | `ease-out` |
| draw-on | 0.8–1.5 s | `ease-in-out` |
| back-and-forth loop | 1.2–2.4 s per direction | `ease-in-out` |
| continuous rotation / travel | 3–8 s per cycle | `linear` |
| stagger between siblings | 0.1–0.15 s | — |

Keep the whole piece 4–8 s. A figure that runs longer than the reader's patience is a video, not a figure.

### Checklist before `save_animation`

- The first frame reads as a complete still (print, thumbnail, reduced-motion fallback).
- The last frame of a loop equals the first.
- Text does not move while it is being read; move the frame, not the labels.
- The filmstrip shows no frame where an element is half-off the canvas.
- The file is under 50 KB; if not, reduce parametric sampling and pattern copies first.
