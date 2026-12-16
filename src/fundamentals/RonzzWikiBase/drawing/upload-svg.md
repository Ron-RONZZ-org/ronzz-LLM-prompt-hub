## UPLOAD TO RONZZWIKIBASE

Upload only after the user validates the figure.

1. **Get the path.** `svg-mcp_export_svg(document_id=…, path="<export root>/<kebab-case>.svg")`
   returns the written absolute path; pass it verbatim to `mediawiki-mcp_upload-file`. If the export fails,
   fix the document — never guess a path.
2. **Check the title.** `mediawiki-mcp_search-page-by-prefix` / `mediawiki-mcp_get-file-info` on
   `File:<Kebab-case>.svg`. An existing file means a revision, not a duplicate.
3. **Resolve the licence.** Own figures are CC BY-NC-SA 4.0 (`Q613`).
   `mediawiki-mcp_embeddable-describe-entity-type(kind="image-facts")` returns the label → Q-id
   map; `mediawiki-mcp_wikibase-search-entities` is the fallback. Never invent a Q-id.
   {{include:licence-requirements}}
4. **Upload.** `mediawiki-mcp_upload-file(filepath=…, title="File:<Kebab-case>.svg",
   text=<File page text>, license="Q613",
   authorEntity="Q147", description=…)`.
   - `Q147` = Rong Martin-Siebler ZHOU; `Q4568` = Veramiko AI. Do not pass a
     free-text `author` for our own figures. The tool takes **one** `authorEntity` Q-id:
     pass `Q147`.
   - The result reports the image item (`Image item ID: Q…`). Add the second author with
     `mediawiki-mcp_wikibase-add-statement(entityId="<item>", propertyId="P6", value="Q4568")`.
   - Existing figure: `mediawiki-mcp_update-file` with the same title. Facts only:
     `mediawiki-mcp_update-file(factsOnly=true, …)`.
   - Omit `sourceUrl` for a self-made figure; the File page is the origin.
5. **File page text.** One-sentence description; the source reference (for a
   plot: APA 7 with DOI and the `Source:` page link; for an illustration: the
   source, or `own work`); then `{{#image-facts:}}`, which renders Licensing
   and Attribution from the item's statements.
6. **Reply** with `[[File:<Name>.svg]]` and nothing else after the upload.

Titles are kebab-case and descriptive: `File:Social-Loafing-Expectancy-Value-95CI.svg`,
not `File:figure1.svg`.
