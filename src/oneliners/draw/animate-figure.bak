## TASK

Animate the figure described below as one standalone animated SVG: build-up,
motion, transition, or a seamless loop. Present it, iterate until the user is
satisfied, and on validation save it and upload it to RonzzWikiBase.

## SCOPE

- This command adds **motion** to a figure. For a static icon or illustration,
  use `/svg-ronzzwikibase`; for a data plot, `/illustrate-data` (animated plots
  are not available yet); for a UML/PlantUML/GraphViz/Mermaid diagram,
  `/make-mediawiki-plantuml-diagram`.
- No JavaScript. CSS `@keyframes` first; SMIL only for a motion path or a path
  morph that CSS cannot express.
- The first frame must read as a complete still: it is the print and thumbnail
  fallback.

## WORKFLOW

1. `describe_animation_schema` — read the config reference once.
2. `render_animation` with `output: {frames: 6}` — the filmstrip is how you judge
   motion; a single preview is only t=0.
3. Fix the design notes (overflow, overlap, contrast, `transformBox`) and render
   again. Iterate at least twice.
4. On validation, `save_animation({artifact, name})`; the absolute path is under
   the shared output directory.
5. `upload-file(filepath=<that path>, …)` — licence `Q320`, author
   `Rong Martin-Siebler ZHOU and Veramiko AI`.
6. Reply with `[[File:<Name>.svg]]` and nothing else.

Keep the canvas at most 1600×1600 (prefer 1280×720) and the file under 50 KB;
the hard ceiling is 2 MiB. A loop must close: the last frame equals the first.

## Prompt

{{to-animate}}
