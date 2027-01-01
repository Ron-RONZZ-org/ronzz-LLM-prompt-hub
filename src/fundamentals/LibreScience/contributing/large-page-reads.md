### Large page reads: export to file

- **Whole-page reads go to file.** For a page too large for the conversation, or
  any page you will edit, call
  {{tool:mediawiki-mcp:export-page-to-file}}(title=…, content='source',
  outputDir="/veramiko/<session-id>/"). It writes
  `<title>-<rev>-<site>-OUTLINE.wiki` next to `-SOURCE.wiki` /
  `-RENDERED-CONTENT.html` (content='html' or 'both') and returns their paths,
  byte sizes and SHA-256 digests plus `latestRevisionId` — the body never
  crosses the conversation.
  - The `-OUTLINE.wiki` file holds the numbered section outline, with the
    numbers `section=` accepts. Read it first when you can read local files:
    opencode sees the writer's `/veramiko/<session-id>/` as
    `/tmp/veramiko/<session-id>/`.
  - Keep the exported `-SOURCE.wiki` file as your working draft: edit it
    locally and, when you write the page back, pass its writer-visible path as
    `sourcePath` with `latestId` from the export response.
  - For a small page, one section, or a body you want inline, use
    {{tool:mediawiki-mcp:get-page-content}} (`section=N`,
    `content='outline'`, `maxBytes`) as before.
