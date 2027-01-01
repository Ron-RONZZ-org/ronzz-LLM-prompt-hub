### Long page bodies and `sourcePath` in Open WebUI

Open WebUI's code-interpreter sandbox is not mounted in the wiki writer, so do not pass a sandbox path as `sourcePath`. For a page write:

- Save a long page body once with `save_payload` and pass the returned `@payload:<id>` reference as `source` / `content`; keep the reference for retries and do not paste the body again.
- For a revision, prefer a narrow page operation (`find-replace`, a section-scoped replace, or `append`) over resending the whole page, and always pass `latestId` from a fresh {{tool:mediawiki-mcp:get-page-content}}.
- If an MCP tool already wrote the draft file into the writer-visible `/veramiko` mount, pass that `/veramiko/...` path as `sourcePath` instead of inline text. Never invent a `/veramiko` path.
- Write an exported page back with {{tool:mediawiki-mcp:update-page}}(sourcePath=<writer-visible path>, latestId=<latestRevisionId>).

{{include:LibreScience/contributing/large-page-reads}}
