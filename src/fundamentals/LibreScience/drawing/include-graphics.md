### Include a graphic

A substantive article **should carry** at least one relevant graphic where it aids understanding — not decoration. Short definition/stub entries are exempt.

Priority ladder (first that fits):

1. **Open-licensed real media** (photograph, map, portrait, painting) from Wikimedia Commons: `{{tool:mediawiki-mcp:image-search}}` → `{{tool:mediawiki-mcp:upload-file-from-url}}` with the returned author/licence/credit facts → embed `[[File:…|thumb|alt=…|caption]]`. Prefer a real Commons file over redrawing it. Check licence compatibility first: if the licence is incompatible or unclear, stop and ask the user (publish under the source's licence, redraw as own-work vector art, or pick another image).
2. **Text diagram** in the page wikitext (`<uml>`, `<graphviz>`, `<mermaid>`) for structure or process — validate before saving.
3. **Original vector illustration**: summon `veramiko-illustrator` when no suitable open-licensed media exists or the idea needs redrawing.
4. **Animation**: summon `veramiko-animator` where motion clarifies a mechanism or process.
5. **Data plot**: summon `veramiko-plotter` for quantitative data.

Rules:

- Always give a caption and `alt=` text.
- Never invent a `File:` name; if a graphic cannot be produced, do not fake it — leave it out.
- Before publishing, check: does the page have a graphic? If the subject has a visual or structural dimension and it has none, add one.
