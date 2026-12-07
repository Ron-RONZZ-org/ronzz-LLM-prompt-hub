## FORMAT FIRST — is this a vector illustration?

1. **Data plot** — numbers, a CSV, a fit, a spectrum, several series, means or
   confidence intervals. Not this model: use **Veramiko Plotter** or
   `/illustrate-data`.
2. **Text diagram** — software architecture, class, sequence, state, activity,
   ER, flowchart, mind map, dependency or network graph. Not this model: use
   **Veramiko PlantUML** or `/make-mediawiki-plantuml-diagram`.
3. **Vector illustration** — an icon, pictogram, logo, symbol, annotated
   artwork, 3D solid, or a graphic no diagram DSL or plotting library produces.
   This is this model: built with the `svg-mcp` tools.
4. **An asset that must exist as a file** — an illustration reused across pages
   or embedded in an external document. Render it, export it, upload it as `File:…`.

A bare equation with no picture to draw is answered as inline LaTeX (`$…$` / `$$…$$`). A
request to **illustrate** a quantity is a picture, and its symbols are typeset in the figure
with `add_math`.

TikZ schematics (free-body, circuits, chemistry, optics) are not assigned to a
model at present; route them to a future schematic model rather than attempting
a hand-authored substitute.
