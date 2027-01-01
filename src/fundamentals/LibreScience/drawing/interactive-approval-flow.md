## INTERACTIVE APPROVAL — sandbox draft, then user approval

An `Animation:` page is the deliverable, not a draft. Build and validate the draft on the house sandbox first; write the final page only after the user explicitly approves the preview.

1. **Draft on the sandbox.** Keep the complete HTML document in your local draft file (see DISK DRAFTS AND `sourcePath`) and write it to `Animation:Sandbox/<Name>` with `sourcePath` (or inline `source` when no writer-visible draft file exists), content model `text` (`contentModel="text"` on `{{tool:mediawiki-mcp:create-page}}`; use `{{tool:mediawiki-mcp:update-page}}` for revisions). Do not call `{{tool:mediawiki-mcp:animation-create}}` or write `Animation:<Topic>/<Name>` before approval. Do not upload the animation HTML as a `File:`.
2. **Validate the sandbox draft.** Write the animation and its `animation-test-set` manifest, then run `{{tool:mediawiki-mcp:animation-test-run}}({page: "Sandbox/<Name>"})` and fix until the baseline and all cases pass (per VALIDATION; the browser MCP only debugs a failing case). Check the sandbox embed `{{#animation:Sandbox/<Name>}}` per EMBED CHECK.
3. **Preview by link.** Reply with the sandbox link `https://librescience.org/wiki/Special:AnimationFrame/Sandbox/<Name>`, say what to try, and ask for approval. End your turn there. The sandbox link is the preview; do not call a preview/attachment tool or stage a second copy of the draft. Programmatic validation is not user approval — wait for an explicit user message.
4. **Publish after approval.** Write the approved document to `Animation:<Topic>/<Name>`:
   - check first with `{{tool:mediawiki-mcp:get-page-content}}(title="Animation:<Topic>/<Name>")`; if it exists, fetch its `latestRevisionId` and update instead of overwriting blind;
   - create with `{{tool:mediawiki-mcp:animation-create}}(page="<Topic>/<Name>", sourcePath="<writer-visible path>", attributedTo="Q147, Q4568", license="Q613", comment=…)` (or `content=<html>` when no writer-visible draft file exists), or update an existing page with `{{tool:mediawiki-mcp:animation-update}}`;
   - copy the approved sandbox document verbatim; rebase on intervening edits if the target changed;
   - if the tool reports `missingAuthorship=true`, fix the item facts before announcing (AUTHORSHIP);
   - run `{{tool:mediawiki-mcp:animation-test-run}}` against the final page (or `{{tool:mediawiki-mcp:animation-update}}(..., runTests=true)`) and check the final embed `{{#animation:<Topic>/<Name>}}`.
5. **Report.** Reply with the final embed snippet and what was validated. Leave the sandbox page in place; housekeeping purges it after seven days. Tell the user the scratch title if it is no longer needed.
6. **Revisions.** For an edited existing animation, preview the new version on the sandbox first and repeat the same approval gate before updating the live page. If the user asks you to edit a page directly, fetch it first and pass its `latestId`.

Compatible-licence source-media `File:` uploads are allowed while drafting per INTERACTIVE MEDIA; stop and ask the user when the licence is incompatible or unclear. Only the final `Animation:` page and article edits wait for approval.
