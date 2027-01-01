## GEOGEBRA APPROVAL — sandbox draft, then user approval

A reusable `GeoGebra:` page is the deliverable, not a draft. Build and validate the draft on the house sandbox first; write the final page only after the user explicitly approves the preview. An inline `<geogebra>` snippet has no page to publish and follows the one-off path in GEOGEBRA ON LIBRE SCIENCE.

1. **Draft on the sandbox.** Keep the commands in a local draft file (see DISK DRAFTS AND `sourcePath`) and write them to `GeoGebra:Sandbox/<Name>` with `sourcePath` (or inline `source` when no writer-visible draft file exists), content model `text` (`contentModel="text"` on `{{tool:mediawiki-mcp:create-page}}`; use `{{tool:mediawiki-mcp:update-page}}` for revisions). Do not call `{{tool:mediawiki-mcp:geogebra-create}}` or write `GeoGebra:<Topic>/<Name>` before approval.
2. **Validate the sandbox draft.** Validate `{{#geogebra:GeoGebra:Sandbox/<Name>}}` in the real applet per VALIDATE — parse the exact snippet, check every object and error, and inspect the screenshot. Fix the sandbox and repeat until clean.
3. **Preview by link.** Reply with the sandbox link `https://librescience.org/wiki/GeoGebra:Sandbox/<Name>`, say what to drag or check, and ask for approval. End your turn there. The sandbox link is the preview; do not call a preview/attachment tool or stage a second copy of the draft. Programmatic validation is not user approval — wait for an explicit user message.
4. **Publish after approval.** Write the approved commands to `GeoGebra:<Topic>/<Name>`:
   - check first with `{{tool:mediawiki-mcp:get-page-content}}(title="GeoGebra:<Topic>/<Name>")`; if it exists, update with `{{tool:mediawiki-mcp:geogebra-update}}` (content and/or facts) instead of overwriting blind;
   - create with `{{tool:mediawiki-mcp:geogebra-create}}(page="<Topic>/<Name>", sourcePath="<writer-visible path>", attributedTo="Q147, Q4568", license="Q613", comment=…)` (or `content=<commands>` when no writer-visible draft file exists);
   - copy the approved sandbox commands verbatim; rebase on intervening edits if the target changed;
   - if the tool reports `missingAuthorship=true`, fix the item facts before announcing (AUTHORSHIP);
   - re-validate the final embed `{{#geogebra:<Topic>/<Name>|…}}`.
5. **Report.** Reply with the final `{{#geogebra:<Topic>/<Name>|…}}` embed (including any per-embed extras) and what was validated. Leave the sandbox page in place; housekeeping purges it after seven days. Tell the user the scratch title if it is no longer needed.
6. **Revisions.** For an edited existing construction, preview the new version on the sandbox first and repeat the same approval gate before updating the live page. If the user asks you to write the embed into a page, fetch that page first and pass its `latestId`.
