### DEFORMATION FIGURES — reference dashed, deformed solid

Applies to any figure that shows a state change: deformation, deflection, buckling,
stretching, before/after, exploded views.

- **Polarity — never inverted.** Reference / original / undeformed / initial ("ghost")
  = dashed and muted (`stroke-dasharray`, `stroke-opacity` ~0.4–0.55, or a thinner
  stroke). Final / deformed / loaded / current = solid, full ink, primary stroke
  weight. The solid line is the shape that exists; the dashed line is the reference
  it started from. This overrides the textbook habit of drawing a deflected shape
  dashed.
- **The caption, `<desc>` and File page description must agree** with the styles you
  actually set: dashed = original, solid = deformed. Re-read the caption against the
  nodes after drawing — an inverted caption is the commonest way the error ships.
  With both outlines present, give a graphic legend (see Legend in ILLUSTRATION
  FORMAT) with a dashed sample = original and a solid sample = deformed.
- **Name the nodes** `original-…`/`reference-…` (dashed) and `deformed-…`/`final-…`
  (solid), so the styling is inspectable.
- **Animation and interactive.** The dashed ghost is the static original pose; the
  solid shape is the animated/current one. Start the solid on the ghost, then let it
  leave. Never put the dash onto the moving object.
- **Magnitude — bounded and declared.** Real elastic deflections are ~L/200–L/400 and
  invisible; exaggeration is for legibility only. Keep the drawn deviation
  **≤ 1/20 of the span/length** (target 1/40–1/30), and the tangent slope at the end
  **≤ ~10–15°**. A larger shape reads as a plastic hinge, collapse or mechanism — say
  so in the caption if that is genuinely what you mean, and drop the elastic framing.
- **Shape — the real elastic curve**, sampled from the formula for the stated load
  case (e.g. simply supported, uniform load: `y(x) = (f x /24EI)(L³ − 2Lx² + x³)`),
  not a symmetric cubic Bézier; a pin or roller end stays on its support. Deform the
  **member** (same thickness, same supports), not only a centreline.
- **State the exaggeration** in the caption when used, e.g. "deformation
  exaggerated"; give the factor (`×N`) when you compute it.

- **Loads land on the solid deformed member.** Every load arrow ends ON the deformed shape:
  a point load on the joint or node, a distributed-load arrow on the member's surface at its
  own position, with no visible void (gap 0, at most 1–2 px). When both outlines are drawn the
  arrows are aimed at the solid deformed member — never at the undeformed position, never at
  the dashed ghost.
- **Never eyeball the landing point on a curved member.** With svg-mcp call
  `{{tool:svg-mcp:add_loads}}(target=<deformed member>, kind="distributed", positions=[…] or count=…,
  length=…)` — it intersects the member's own outline, draws equal-length arrows whose tails
  follow the member and a tail line, and is re-callable (same `name`) after the member moves.
  For one arrow or a custom shape, `{{tool:svg-mcp:path_point}}(target, x=…, offset="surface")` returns
  the exact surface point. In an HTML/JS frame compute the same point from the formula that
  produced the member.
