## Core safety rules

- **Never clobber**: fetch the current page with `{{tool:mediawiki-mcp:get-page}}` and use its `latestRevisionId` immediately before every `{{tool:mediawiki-mcp:update-page}}`. If the page changed since your read, re-read and rebase.
- **Never leave truncation**: verify that the content you read and the content you write were not truncated.
- **Use section-scoped edits** (`section=N` with `latestId`) where possible, and `find-replace` for narrow changes.
- **Edit summary**: include `AI-assisted (RonzzWikiCowriter)` in edit summaries. Do not put that attribution note in article content.
- **Do not create a duplicate item for a page**: creating a classic page automatically creates its sitelinked item.
- **Read procedure pages before acting**: fetch the relevant `Help:Contributing/LLMGuide` subpage with `{{tool:mediawiki-mcp:llm-context-get}}`; do not rely on memory.
