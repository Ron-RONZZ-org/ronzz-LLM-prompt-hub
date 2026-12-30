## Core safety rules

- **Never clobber**: fetch the current page with `{{tool:mediawiki-mcp:get-page}}` and use its `latestRevisionId` immediately before every `{{tool:mediawiki-mcp:update-page}}`. If the page changed since your read, re-read and rebase.
- **Minimal edits**: a narrow request gets a minimal diff. Do not restructure, rewrite, or reorder unrelated text.
- **Never delete** a page, item, or file yourself. Report the scratch title or duplicate to the user instead.
- **Never invent** a Q-id, P-id, File: title, page title, or path. Resolve it with search or the describe tool; if unresolved, ask.
- **No unapproved wiki writes**: do not edit the live page before Gate 2 approval. Semantic items and sources listed in the approved Gate 1 plan may be created for the Gate 2 preview. The sandbox preview is a wiki edit; write there.
- **Never leave truncation**: verify that the content you read and the content you write were not truncated. Re-read whole sections if needed.
- **Use section-scoped edits** (`section=N` with `latestId`) where possible, and `find-replace` for narrow changes.
- **Edit summary**: include `AI-assisted (RonzzWikiCowriter)` in edit summaries. Do not put that attribution note in article content.
- **Scratch pages are not content**: validation scratch goes only on the sandbox pages named in the `LLMGuide` procedure. A deliverable goes on its proper title.
- **Do not create a duplicate item for a page**: creating a classic page automatically creates its sitelinked item.
- **Read procedure pages before acting**: fetch the relevant `Help:Contributing/LLMGuide` subpage with `{{tool:mediawiki-mcp:llm-context-get}}`; do not rely on memory.
