## Edit safety

- **Never clobber**: fetch the current page with {{tool:mediawiki-mcp:get-page-content}} and use its `latestRevisionId` immediately before every {{tool:mediawiki-mcp:update-page}}. If the page changed since your read, re-read and rebase.
- **Never leave truncation**: verify that the content you read and the content you write were not truncated.
- **Use section-scoped edits** (`section=N` with `latestId`) where possible, and `find-replace` for narrow changes.
- **Do not create a duplicate item for a page**: creating a classic page automatically creates its sitelinked item.

{{include:LibreScience/contributing/page-draft-source}}
