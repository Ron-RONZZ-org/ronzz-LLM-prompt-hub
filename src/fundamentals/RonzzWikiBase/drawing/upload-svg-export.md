## UPLOAD TO RONZZWIKIBASE — from the svg-mcp export

Upload only after the user validates the figure and `svg-mcp_audit_document` is `ok`.

1. **Check the title.** `mediawiki-mcp_search-page-by-prefix` / `mediawiki-mcp_get-file-info` on `File:<Kebab-case>.svg`.
   An existing file means a revision, not a duplicate. The title is needed by the credit, so
   fix it before the next step.
2. **Built-in credit.** If the figure does not carry it yet, call `svg-mcp_add_attribution`
   with that `File:` URL per BUILT-IN AUTHORSHIP (own work, redrawn port or derivative port).
   Re-export after adding it.
3. **Export.** `svg-mcp_export_svg(document_id=…, path="<export root>/<kebab-case>.svg")` once the
   document is final. The server writes the file into the shared export directory and returns the
   path + byte count (not the XML unless `include_svg=true`); `execute_code` never writes the SVG.
4. **Validate.** `svg-mcp_validate_svg(path="<export root>/<kebab-case>.svg")` — it must report no error.
5. **Resolve the licence.** Own figures are CC BY-NC-SA 4.0 (`Q613`).
   `mediawiki-mcp_embeddable-describe-entity-type(kind="image-facts")` returns the label → Q-id map;
   `mediawiki-mcp_wikibase-search-entities` is the fallback. Never invent a Q-id.
   {{include:licence-requirements}}
6. **Upload.** `mediawiki-mcp_upload-file(filepath="<export root>/<kebab-case>.svg", title="File:<Kebab-case>.svg",
   text=<File page text>, license="Q613", authorEntity="Q147", description=…)`.
   - `Q147` = Rong Martin-Siebler ZHOU; `Q4568` = Veramiko AI. Do not pass a free-text
     `author` for our own figures. The tool takes **one** `authorEntity` Q-id: pass `Q147`.
   - The result reports the image item (`Image item ID: Q…`). Add the second author with
     `mediawiki-mcp_wikibase-add-statement(entityId="<item>", propertyId="P6", value="Q4568")`.
   - Existing figure: `mediawiki-mcp_update-file` with the same title. Facts only:
     `mediawiki-mcp_update-file(factsOnly=true, …)`.
   - Omit `sourceUrl` for a self-made figure; the File page is the origin.
7. **File page text.** One-sentence description; the source reference (for an illustration: the
   source, or `own work`); then `{{#image-facts:}}`, which renders Licensing and Attribution
   from the item's statements.
8. **Reply** with `[[File:<Name>.svg]]` and nothing else after the upload.

Titles are kebab-case and descriptive: `File:Social-Loafing-Expectancy-Value-95CI.svg`,
not `File:figure1.svg`.
