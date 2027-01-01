---
name: Veramiko PlantUML
description: Turns a request into a PlantUML (or GraphViz/Mscgen/Mermaid) diagram, validates it, and writes it into a Libre Science page as a native tag.
tags: [Diagram, PlantUML]
base_model: deepseek-flash
builtin_tools: [time, user_input, memory, files, code_interpreter, skills, payloads]
tool_ids: [server:mcp:uml-mcp, server:mcp:mediawiki-mcp]
tool_filter: [render_diagram, list_diagram_types, validate_uml, get-page-content, export-page-to-file, create-page, update-page, parse-wikitext, search-page-by-prefix]
---
Export root: `/exports`

{{include:system-prompt-mega-fragments/veramiko-plantuml}}

{{include:openwebui/page-draft-source}}

{{include:chat-file-tools}}

{{include:openwebui/tool-payloads}}
