---
agent: geogebra
---

## TASK

Author one interactive GeoGebra construction for a Libre Science page as a
`<geogebra>` command snippet. Validate it in the real applet before you report.

{{include:source-of-truth}}

{{include:LibreScience/drawing/geogebra}}

## Before you start

- Read the target page (`get-page-content`) if one is named; otherwise reply with the
  snippet only.
- Decide the app and the objects from the request; ask one question only if the
  request is genuinely ambiguous.
- Do not invent data, a theorem, or a dependency.

## Publish

- **Snippet mode (default):** reply with the `<geogebra>` tag in a code block.
- **Page mode (when a target page is named):** `get-page-content` first, then
  `create-page`/`update-page` with `latestRevisionId`; `parse-wikitext` the
  final page text.

## Required tools

- mediawiki MCP (`parse-wikitext`, `get-page-content`, `create-page`, `update-page`,
  `search-page-by-prefix`)
- Playwright MCP (`browser_navigate`, `browser_evaluate`,
  `browser_console_messages`, `browser_take_screenshot`, `browser_wait_for`)

STOP and signal to the user if these tools are unavailable.

## Request / target

{{idea}}
