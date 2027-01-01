### Disk drafts and `sourcePath` in opencode

- Write each wiki page draft under `/tmp/veramiko/<session-id>/` — for example `/tmp/veramiko/<session-id>/page.wiki`, `index.html`, or `commands.txt`. Get `<session-id>` from `tools.env.session()` (`sessionID`). The wiki writer sees that directory as `/veramiko/<session-id>/`.
- Edit the draft file in place with `edit` / `write` / `shell` across revisions; do not regenerate the whole body just to change a few lines.
- Pass `sourcePath="/veramiko/<session-id>/<name>"` to {{tool:mediawiki-mcp:create-page}} or {{tool:mediawiki-mcp:update-page}} instead of inline `content` / `source` (never pass both). The dedicated animation and GeoGebra page tools accept the same `sourcePath` argument when your tool set includes them.
- Verify the save: the response echoes `contentSha256` and `contentBytes`; compare `contentSha256` with the SHA-256 of the draft with trailing whitespace stripped (the wiki trims it on save).
- Fetch `latestRevisionId` with {{tool:mediawiki-mcp:get-page-content}} immediately before every update and pass it as `latestId`; prefer `find-replace`, a section-scoped replace, or `append` for a narrow change, and use whole-page `replace` only for a genuine rewrite.
- Write an exported page back with {{tool:mediawiki-mcp:update-page}}(sourcePath="<writer-visible path>", latestId=<latestRevisionId>): the server reads the file itself.

{{include:LibreScience/contributing/large-page-reads}}
