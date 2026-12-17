---
agent: illustrator
---

## TASK

Draw an SVG illustration or icon based on the prompt.

This command is for true vector illustrations. For a data plot, use
`/illustrate-data`; for a UML/PlantUML/GraphViz/Mermaid diagram, use
`/make-mediawiki-plantuml-diagram`.

When done, present the SVG to the user. No extra explanations. Iterate until the
user is satisfied.

On validation, upload to RonzzWikiBase and reply uniquely with:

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

{{include:RonzzWikiBase/drawing/upload-svg}}

## PREVIEW — inspect without polluting the wiki

Before presenting the SVG, call `render-svg` with the final SVG source. It returns
the raster and any warnings. Look at it, compare it with the request, fix what is
wrong, and render again. Present only after the rendering matches the request.

After the upload, `get-file-content` with `format="both"` on the `File:` title
returns the stored raster and the SVG XML for a final check.

{{include:drawing/svg}}

## Prompt

{{to-illustrate}}
