---
description: Rebuild a physical LEGO model from reference photos with the brickcad reference & reproduction pipeline
agent: lego-builder
---
# Rebuilding a physical model from photos

Use this pipeline whenever the user gives a photo (or photos) of a real LEGO build to reproduce digitally —
the parts photo and the build photo as separate views, plus any detail/other-angle photo. Work in
`~/repo/lego-set`; reference state is saved under `references/<name>/`. Do not skip steps or design a free
interpretation: a faithful rebuild uses only the parts, colours and counts visible in the photos.

$ARGUMENTS

## Pipeline (call the tools in this order)

1. **Prepare the photos** — `tools["brickcad"]["reference_add"](path="<photo>", name="<ref>", view="front")`
   (also e.g. `view="parts"`, `view="side"`). It removes the background, crops to the model and returns
   `clean.png`, `mask.png` and metadata. Inspect the cleaned image (view/read the returned path) before going on.
   - A bright neutral backdrop (white paper) is white-balanced from the paper for colours and the comparison,
     and floor shadows touching the border are dropped from the mask (`background_rgb`, `shadow_fraction`,
     `illuminant_gain` in the reply). Enclosed openings (arch windows) stay open in the mask.
   - Skewed/flat elevation: pass `rectify=[[x,y],[x,y],[x,y],[x,y]]` (four corners normalised 0..1 of the
     clean image, order top-left, top-right, bottom-right, bottom-left) to make it orthographic. Rectify a
     rectangular elevation, not a stepped outline.
   - Re-adding the same view keeps its calibration/grid for an unchanged image size (`calibration_kept`).
   - Details: `tools["brickcad"]["reference_crop"](name="<ref>", view="front", box=[x0,y0,x1,y1], zoom=2)`
     (box normalised 0..1; reply gives the box in studs/plates when calibrated).
2. **Identify the parts and colours** — `tools["brickcad"]["parts_search"]` / `tools["brickcad"]["part_info"]` for
   every distinct part (confirm connector data and size), `tools["brickcad"]["colours"](part=...)` for the colours
   it was made in, `tools["brickcad"]["reference_colours"](name="<ref>", view="front", k=8)` for the photo palette.
   A cluster lists its nearest LDraw `candidates` and is `ambiguous` when the best two are within 5 units —
   confirm with `colours(part=...)` (a part is made in specific colours; a green leaf flower is 4727, 4728 has
   no Green). `tools["brickcad"]["reference_grid"]` needs a calibration first.
3. **Write the target inventory** — `tools["brickcad"]["reference_inventory"](name="<ref>",
   add=[{"part": "40066", "color": "Tan", "count": 6, "evidence": "build photo: six arch frames"}, ...])`.
   Only parts listed here belong in the model. The reply shows target vs currently placed (`missing`, `extras`).
4. **Measure and calibrate** — `tools["brickcad"]["reference_calibrate"](name="<ref>", view="front",
   points=[[x1,y1],[x2,y2]], stud_distance=N, unit="stud")` using two points on the cleaned image (normalised
   0..1) a known number of studs apart (or plates/bricks; or `px_per_stud=`). A phone photo is often 3-8% off
   square: pass a vertical pair too (`points_vertical`/`stud_distance_vertical`, or `px_per_stud_y`), or
   `part="40066", span="width"|"height"` to take the distance from the part's own LDU size (`anisotropy` in the
   reply; the grid and crop use both scales). Then
   `tools["brickcad"]["reference_grid"](name="<ref>", view="front")` draws the stud/plate grid; read it to get
   exact cells and levels instead of guessing. Record the overall dimensions (reply: `width_studs`,
   `height_plates`).
5. **Start the guided reproduction** — `tools["brickcad"]["reproduce_start"](name="<ref>")`, then loop with
   `tools["brickcad"]["reproduce_status"](name="<ref>")` and `tools["brickcad"]["reproduce_next"](name="<ref>")`:
   the status gives stages (inventory → measure → build → verify), inventory diff, model health, the last
   refused placement (`last_refusal` with its hints), and the next recommended calls. Work the
   recommendations one at a time; re-read status after each stage. The status and verify write a
   `model_snapshot.mpd` beside the reference: the session lives in memory, so save the model after each
   stage (`tools["brickcad"]["save_model"]`) and the snapshot is the fallback.
6. **Build with the one-step tools** (progressive, bottom-up):
   - New model: `tools["brickcad"]["new_model"]`, then `tools["brickcad"]["place_on_grid"]` /
     `tools["brickcad"]["place_many"]` for stud-grid parts: `cell=[i, k]`, `level=L` read from the grid.
     Place the repeated large parts first (e.g. the 40066 frames), then their courses.
   - A wall is often two studs deep: a 40066 tower can be a front and a back frame (`k=0` and `k=1`). A
     40066's outer corner cells top out three plates below its inner studs — that is where a staggered
     3307/3455 arch seats (`seats(..., onto=[a, b], to_all=True)`). A `4728`/`4727`/`24866` flower has a
     single-cell base with a 2x2 overhang: leave a cell between it and a frame or plate it collides. The 2x2
     flowers cannot join the two rows of a wall — a hidden `3022` 2x2 plate does, and `check()` reports one
     piece only when something joins them.
   - Bridging/connecting pieces: before placing a piece that sits on or links existing parts, call
     `tools["brickcad"]["seats"](part, onto=[id1, id2], to_all=True)` — e.g. a 3455 arch spanning two 40066
     frames is one of the seats with joints on both — then `tools["brickcad"]["attach"](part, color, onto=[...],
     seat=k)` (same arguments as seats). Never guess a `level=` on another part's top.
   - A **refused** placement (`error: refused: ... would join nothing - it rests on the smooth top ...`) places
     nothing: fix it (seat it on a stud with `seats`/`attach`, or lay a studded part under it). A part that
     floats or sits off the studs keeps its warning and `check()` reports it loose - fix that too.
     `allow_unjoined=True` is only for a part the user means to lie loose (e.g. a tipper bed); use it sparingly.
   - Verify each stage with `tools["brickcad"]["check"]` (zero collisions, every part joined) and
     `tools["brickcad"]["sturdiness"]`; `tools["brickcad"]["assembly_check"]` for the building order.
7. **Compare against the photo** — `tools["brickcad"]["reference_verify"](name="<ref>", view="front",
   min_iou=0.55)` (or `tools["brickcad"]["reproduce_verify"](name="<ref>")`, which also runs `check` and
   `assembly_check`). It renders the model orthographically, normalises both silhouettes to their content
   boxes and returns `silhouette_iou`, `colour_mae`, `aspect_diff` and a side-by-side/overlay image path (the
   scores are printed on the image). Inspect the image and fix what differs (missing/extra parts, proportions,
   silhouette); repeat until the comparison passes. The overlay shows red = reference only, blue = model
   only, green = both.
8. **Close** — `tools["brickcad"]["reproduce_finish"](name="<ref>")` requires the inventory fully placed (no
   missing, no unlisted extras), the model check ok and a passed comparison; otherwise it returns the issues.
   If the user accepts remaining deviations, call it with `accept_deviations="<reason>"`. It writes
   `references/<ref>/report.md`; `tools["brickcad"]["reproduce_report"](name="<ref>")` rewrites the report
   without closing or reopening; a later comparison that fails reopens a finished reproduction.
9. **Package and publish** — save the model (`tools["brickcad"]["save_model"]`), build instructions / BOM /
   renders as usual. When publishing, pass the wiki's default licence, **`license="Q613"`**
   (CC BY-NC-SA 4.0) to `tools["mediawiki-mcp"]["lego-publish"]` / `tools["mediawiki-mcp"]["lego-manual-update"]`
   — never CC BY-SA 4.0 (`Q320`). Show the renders/package first and publish only after the user approves.

## Rules

- Every part in the BOM must be visible in the photos (or the parts photo); do not invent scenery or extra
  decorations. If a part is ambiguous, crop and inspect it before deciding.
- Read every tool reply: `errors`, `missing`, `extras`, `joined_to_nothing`, `verdict.ok`; act on them.
- Reference state and processed images live under `references/<ref>/` in `~/repo/lego-set`; keep them for the
  report and later continuation.
- To show the model to the user, call `tools["brickcad"]["open_studio"]` and give them the URL it returns.
