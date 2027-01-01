## TOOL CHOICE — motion

| The request is | Use |
|---|---|
| move, fade, rotate, scale, draw-on, loop, build-up, camera pan | `{{tool:svg-mcp:add_animation}}` |
| an element travelling along a path, or a transform CSS replaces | `{{tool:svg-mcp:add_smil_animation}}` |
| judging the motion across time | `{{tool:svg-mcp:render_filmstrip}}` |
| one exact instant (layout, a still) | `{{tool:svg-mcp:render_document}}(..., at=seconds)` |
| what is live, and whether frames can show it | `{{tool:svg-mcp:list_animations}}` |
| removing one | `{{tool:svg-mcp:delete_animation}}(name=…)` |
| a static illustration | not this model: Veramiko Illustrator |
| a data plot | not this model: Veramiko Plotter |
| an interactive HTML/JS figure | not this model: Veramiko Interactive |

### `{{tool:svg-mcp:add_animation}}`

- Input: `targets` (one handle or a list), `keyframes` (≥ 2 stops, each
  `{offset, properties}`; `offset` is 0–1, 0–100, or `"from"`/`"to"`), `duration`
  (`1.5` or `"1.5s"`), plus `easing`, `delay`, `iterations`, `direction`, `fill`,
  `transform_origin`, `stagger`, `name`, `dash`.
- `targets` accepts the handle grammar (`id:`, `name:`, `path:`); a group animates as one node.
- `stagger` offsets a target list — the build-up recipe is one call, not N.
- Re-adding a name **replaces** that track, so iterate freely; `{{tool:svg-mcp:add_animation}}` never stacks.
- `transform_origin="center"` (the default) rotates/scales about the node's bounding-box centre;
  a translate is origin-independent. `[x, y]` pins a point, `null` uses the coordinate origin.
  For a track that rotates or scales, the emitter writes `transform-box:view-box` and
  `transform-origin:<x>px <y>px` into every keyframe stop (`"center"` is resolved from the live
  node the same way the filmstrip's sampler does), so a browser scales a bar from its baseline
  and turns a dial about its centre. Do not hand-write `transform-origin` in keyframes — that
  only overrides the track's origin.
- `dash="auto"` on a `<path>` is a draw-on: the stroke length is measured and re-measured
  whenever the geometry changes. Pass a number to pin a length.
- Several tracks on one node compose (a draw-on plus a pulse), and several tracks can share a
  node without classes.
- A transform track **replaces** the target's static `transform` while playing; fold any static
  offset into the keyframes or wrap the node in a parent group (`motion-static-transform` warns).
- Keyframe `fill`/`stroke` values may name a theme token (`"ink"`, `"series-2"`, `"var(--ink)"`);
  it resolves at every materialisation against the loaded theme, so a variant switch follows.
- `{{tool:svg-mcp:delete_node}}`/`{{tool:svg-mcp:delete_nodes}}` drop animation tracks targeting the node or its
  descendants; use `{{tool:svg-mcp:delete_animation}}(name=…)` to remove a track while keeping the node.
- `{{tool:svg-mcp:duplicate}}` names a copy `-copy`, then `-copy-2`, `-copy-3`, … so the copy never collides
  with an existing name.

### `{{tool:svg-mcp:add_smil_animation}}`

Reserve it for what CSS cannot express:

| what | call |
|---|---|
| motion along a path | `kind="animateMotion", path="M …", rotate="auto", dur="4s"` |
| rotate / scale / translate | `kind="animateTransform", type="rotate", from_value="0", to_value="360"` |
| one presentation attribute | `kind="animate", attribute_name="opacity", from_value="0", to_value="1"` |

`repeat_count="indefinite"` loops; `fill_mode="freeze"` holds the last state. `calc_mode` is
`paced` by default for `animateMotion` and `linear` otherwise; `linear`, `discrete` and `paced`
are sampled. `key_times` and `key_points` are **semicolon-separated** lists in 0–1 (e.g.
`"0;0.4;0.7;1"`); malformed or length-mismatched lists are rejected at
`{{tool:svg-mcp:add_smil_animation}}`. A path morph (`attribute_name="d"`) is accepted but **not
samplable**: filmstrip frames show the base path, `{{tool:svg-mcp:list_animations}}` reports
`samplable: false`, and the audit raises `motion-smil-unsampled`.

### `{{tool:svg-mcp:render_filmstrip}}`

`{frames: 2–10, width, path}` returns one labelled strip of frozen frames plus a text summary
(the sample times and any frame notes). This is the only way to judge motion: a single
`{{tool:svg-mcp:render_document}}` proves nothing about movement. Use 6 frames by default.

### Limits and errors

- Frames 2–10; canvas ≤ 1600×1600; keep the export under 50 KB (hard ceiling 2 MiB).
- An unknown target is `NodeNotFound`; a bad offset, duration, easing enum or a single-stop
  keyframe list is rejected with the offending field named — fix that field, do not retry the
  same call.
- A rejected `{{tool:svg-mcp:add_animation}}` changes nothing in the document.
- `{{tool:svg-mcp:add_math}}` and every creation primitive accept `parent=` (a group/layer handle);
  coordinates are in the parent's frame.
- `execute_code`, when offered in the chat, is only for arithmetic (path fractions, arc-length
  spacing, coordinates) — never for emitting SVG. If it is not offered, compute by hand and
  continue.
- Every tool call is one JSON object: quote string fields (`session_id`, `document_id`, names).
  An unquoted UUID is invalid JSON and the call is rejected before it runs.
