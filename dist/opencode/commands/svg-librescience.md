---
description: svg LibreScience
agent: illustrator
---

## TASK

Draw an SVG illustration or icon based on the prompt.

This command is for true vector illustrations. For a data plot, use
`/illustrate-data`; for a UML/PlantUML/GraphViz/Mermaid diagram, use
`/make-mediawiki-plantuml-diagram`.

When done, present the SVG to the user. No extra explanations. Iterate until the
user is satisfied.

On validation, upload to Libre Science and reply uniquely with:

[[File:{file-name}]]

## STAGING — file → wiki

1. Write the final SVG to a staging file that the wiki writer can read, using
  your client's file-writing tool. The shared preview volume is `/veramiko`
  (container path `/tmp/veramiko`); files written there are visible to the
  writer. If your client's code interpreter writes into an upload directory
  instead, list the written path in its result.
2. Take the staged path and pass it verbatim as `filepath` to `upload-file`.
3. If the write or upload fails, read the error and fix the call. Never retry
  an identical failing call.

## UPLOAD TO LIBRE SCIENCE

Upload only after the user validates the figure.

1. **Get the path.** `tools["svg-mcp"]["export_svg"](document_id=…, path="<export root>/<kebab-case>.svg")`
   returns the written absolute path; pass it verbatim to `tools["mediawiki-mcp"]["upload-file"]`. If the export fails,
   fix the document — never guess a path.
2. **Check the title.** `tools["mediawiki-mcp"]["search-page-by-prefix"]` / `tools["mediawiki-mcp"]["get-file-info"]` on
   `File:<Kebab-case>.svg`. An existing file means a revision, not a duplicate.
3. **Resolve the licence.** Own figures are CC BY-NC-SA 4.0 (`Q613`).
   `tools["mediawiki-mcp"]["embeddable-describe-entity-type"](kind="image-facts")` returns the label → Q-id
   map; `tools["mediawiki-mcp"]["wikibase-search-entities"]` is the fallback. Never invent a Q-id.
   Figures we created from scratch carry the wiki's default licence (`Q613`, CC BY-NC-SA 4.0). Figures adapted from works of others keep the source's licence terms where required (e.g. ShareAlike); otherwise they also carry the wiki's default licence (`Q613`). Resolve any licence label to its Q-id from the wiki's licence vocabulary rather than guessing.

4. **Upload.** `tools["mediawiki-mcp"]["upload-file"](filepath=…, title="File:<Kebab-case>.svg",
   text=<File page text>, license="Q613",
   authorEntity="Q147", description=…)`.
   - `Q147` = Rong Martin-Siebler ZHOU; `Q4568` = Veramiko AI. Do not pass a
     free-text `author` for our own figures. The tool takes **one** `authorEntity` Q-id:
     pass `Q147`.
   - The result reports the image item (`Image item ID: Q…`). Add the second author with
     `tools["mediawiki-mcp"]["wikibase-add-statement"](entityId="<item>", propertyId="P6", value="Q4568")`.
   - Existing figure: `tools["mediawiki-mcp"]["update-file"]` with the same title. Facts only:
     `tools["mediawiki-mcp"]["update-file"](factsOnly=true, …)`.
   - Omit `sourceUrl` for a self-made figure; the File page is the origin.
5. **File page text.** One-sentence description; the source reference (for a
   plot: APA 7 with DOI and the `Source:` page link; for an illustration: the
   source, or `own work`); then `{{#image-facts:}}`, which renders Licensing
   and Attribution from the item's statements.
6. **Reply** with `[[File:<Name>.svg]]` and nothing else after the upload.

Titles are kebab-case and descriptive: `File:Social-Loafing-Expectancy-Value-95CI.svg`,
not `File:figure1.svg`.

## PREVIEW — inspect without polluting the wiki

Before presenting the SVG, call `render-svg` with the final SVG source. It returns
the raster and any warnings. Look at it, compare it with the request, fix what is
wrong, and render again. Present only after the rendering matches the request.

After the upload, `get-file-content` with `format="both"` on the `File:` title
returns the stored raster and the SVG XML for a final check.

## METHOD — programmatic first (mandatory)

This contract is for hand-authored SVG illustrations. Data plots use
`LibreScience/drawing/plot-style` and matplotlib instead.

Generate the SVG with a script (Python + `xml.etree.ElementTree`/plain string
builder; `svgwrite` is not installed) rather than writing markup by hand. The script must:

1. Declare all sizes as multiples of a base unit `u` (see SIZING CONTRACT). No absolute pixel font-sizes anywhere.
2. Compute every label's bounding box (assume advance width ≈ 0.55 × font-size per character for serif) and place labels by search: move a colliding label to the nearest free slot, then to an additional row at the same font size. Never shrink a label and never let two overlap.
3. Assert the GEOMETRY INVARIANTS. These are fatal: if one fails, fix the geometry and re-run; do not emit the SVG.
4. Run the typography checks (canvas span, label collisions, label-to-stroke clearance) and print them. A failed check means re-place and re-run; if no free slot exists, print the value as a warning and continue. A cosmetic miss must never discard a correct drawing.
5. Emit the SVG from the computed geometry.
6. Print `u`, each font-size, the span-check value, and the geometry audit to stdout for verification.

If the code interpreter is unavailable, stop and tell the user the request must be resent once it is back. Never compute coordinates by hand and never hand-write an SVG in that situation: a three-dimensional figure needs a solver, not generated text, and a confident-looking wrong figure is worse than none.

## SIZING CONTRACT

- `viewBox` must be 20 to 40 primary font-sizes across its smaller dimension. Derive canvas size from this, not the other way round.
- Base unit `u` is the natural atom of the diagram: tick spacing, node height, band width, shortest labelled segment, row pitch, grid cell, or (smaller canvas dimension ÷ 30). State in the script which atom you chose.
- Font sizes (all same serif family, e.g. Times New Roman):
  - Primary labels (axis numbers, node labels, data values): 0.40 u
  - Secondary labels (axis names, title, legend): 0.35 u
  - Tertiary labels (annotations, callouts): 0.30 u
- Strokes: axes/ticks 0.010 u · connectors 0.07 u · guides 0.07 u · dash pattern 0.015 u · marker radius 0.10 u.
- Font family must be identical for every text element; font sizes must come only from the tiers above (no ad-hoc sizes).

## GEOMETRY INVARIANTS

The script asserts these and prints the audit. A failure is fatal.

- One projection function produces every coordinate. No coordinate is typed into the markup by hand.
- Two-dimensional figures: every point used by more than one element is computed once and referenced by name.
- Three-dimensional figures: define the projection once, for example `screen = (x + k*z, -(y + m*z))` with `y` up, and use it for the solid, the axes, the guides, and the labels.
  - The eight vertices are exactly `{0, v, w, v+w, u, v+u, w+u, v+w+u}`.
  - The twelve edges are exactly the edges of that cube: every endpoint is one of the eight vertices, and every vertex has degree three.
  - Hidden edges are computed, never guessed. Transform the box into its own basis and test, for the midpoint of each edge, whether the ray towards the viewer clips the unit cube. Exactly three edges are hidden, and they meet at the far vertex along the viewing direction.
  - The altitude from the tip of `u` to the base plane lands at `u` minus its component along the base normal; the foot lies in the base plane, and `|u - foot|` equals that component.
  - Arrowheads, arcs, and right-angle marks are placed from the same projected points, and their size is a multiple of `u`.

## LAYOUT CONTRACT

- Every label on a shared baseline uses the identical `y`.
- If labels would collide, move the offenders to an additional row at the SAME font size — never shrink them, never let them overlap.
- Collision check per row: `font-size ≤ L / (N · (0.55·n + 0.2))`, where L = row length, N = label count, n = chars per label. If it fails, drop minor ticks, stagger rows, or extend the axis.
- Every annotation/point must have the required guides (e.g. dashed lines to both axes) drawn before labels, with labels placed just outside the point/label.

## BASE IMAGE / OVERLAY — when the user supplies artwork

If the user attaches an image and asks for labels, arrows, axes or annotations **on top of it**, that image is the artwork. Do **not** redraw, trace or vectorise it.

1. Read the attachment from `ATTACHMENTS`, the list of `{"name", "path"}` entries the interpreter defines for the files on the current user message, matching by file name. If it is not there, stop and ask the user to re-attach it; do not reconstruct the artwork from the prompt text.
2. Embed it unchanged in the SVG. For a raster base:

   ```python
   import base64
   data = base64.b64encode(Path(ATTACHMENTS[0]["path"]).read_bytes()).decode()
   # <image href="data:image/png;base64,{data}" x="0" y="0" width="W" height="H"/>
   ```
   Set the SVG `viewBox` from the image's own `width`/`height` (or scale both by the same factor). A raster base stays a raster.
3. Add only the requested labels and guides as text/line elements, positioned from the base image's dimensions. If you cannot inspect the image, ask the user for the positions instead of guessing.
4. Keep it a single self-contained SVG. The embedded image makes the file large; that is expected.
5. For a vector base (SVG), read its XML and reuse its coordinate system; do not trace it either.

## OUTPUT

- Single self-contained SVG (inline `<style>` preferred; classes for `label`, `plabel`, `axis`, `tick`, `dashed`, `point`).
  - proper contrast with background
- Valid XML, closed tags, quoted attributes, no truncated output.

## Prompt

$ARGUMENTS
