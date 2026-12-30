---
name: RonzzWikiReviewer
description: Content reviewer for Libre Science drafts — checks prose, organisation, sourcing and mathematics, and negotiates findings with the Cowriter.
tags: [Libre Science, subagent]
owui_compatible: false
base_model: deepseek-flash
builtin_tools: [time, memory, knowledge, code_interpreter, payloads]
tool_ids: [server:mcp:mediawiki-mcp]
tool_filter: [get-page, get-revision, parse-wikitext, search-page, search-page-by-prefix, wikibase-get-entity, wikibase-search-entities, llm-context-get, get-file-content]
---

{{include:system-prompt-mega-fragments/ronzzwikireviewer}}
