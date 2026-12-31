## UPLOAD TO LIBRE SCIENCE — from the svg-mcp export

Prepare steps 1–5 and the preview first; **upload (step 6) only after the user explicitly approves the preview** and `{{tool:svg-mcp:audit_document}}` is `ok`.

1. **Check the title.** `{{tool:mediawiki-mcp:search-page-by-prefix}}` / `{{tool:mediawiki-mcp:get-file-info}}` on `File:<Kebab-case>.svg`.
   An existing file means a revision, not a duplicate. The title is needed by the credit, so
   fix it before the next step.
2. **Built-in credit.** If the figure does not carry it yet, call `{{tool:svg-mcp:add_attribution}}`
   with that `File:` URL per BUILT-IN AUTHORSHIP (own work, redrawn port or derivative port).
   Re-export after adding it.
3. **Export.** `{{tool:svg-mcp:export_svg}}(document_id=…, path="<export root>/<kebab-case>.svg")` once the
   document is final. The server writes the file into the shared export directory and returns the
   path + byte count (not the XML unless `include_svg=true`); `execute_code` never writes the SVG.
   This exported SVG is the preview artifact; preview it and stop before the upload step.
4. **Validate.** `{{tool:svg-mcp:validate_svg}}(path="<export root>/<kebab-case>.svg")` — it must report no error.
5. **Resolve the licence.** Own figures are CC BY-NC-SA 4.0 (`Q613`).
   `{{tool:mediawiki-mcp:entity-describe-type}}(kind="image-facts")` returns the label → Q-id map;
   `{{tool:mediawiki-mcp:wikibase-search-entities}}` is the fallback. Never invent a Q-id.
   {{include:licence-requirements}}
6. **Upload (only after approval).** `{{tool:mediawiki-mcp:upload-file}}(filepath="<export root>/<kebab-case>.svg", title="File:<Kebab-case>.svg",
   text=<File page text>, license="Q613", authorEntity="Q147", description=…)`.
   - `Q147` = Rong Martin-Siebler ZHOU; `Q4568` = Veramiko AI. Do not pass a free-text
     `author` for our own figures. The tool takes **one** `authorEntity` Q-id: pass `Q147`.
   - The result reports the image item (`Image item ID: Q…`). Add the second author with
     `{{tool:mediawiki-mcp:wikibase-add-statement}}(entityId="<item>", propertyId="P6", value="Q4568")`.
   - Existing figure: `{{tool:mediawiki-mcp:update-file}}` with the same title. Facts only:
     `{{tool:mediawiki-mcp:update-file}}(factsOnly=true, …)`.
   - Omit `sourceUrl` for a self-made figure; the File page is the origin.
7. **File page text.** One-sentence description; the source reference (for an illustration: the
   source, or `own work`); then `{{#image-facts:}}`, which renders Licensing and Attribution
   from the item's statements.
8. **Reply** with `[[File:<Name>.svg]]` and nothing else after the upload.

Titles are kebab-case and descriptive: `File:Social-Loafing-Expectancy-Value-95CI.svg`,
not `File:figure1.svg`.
