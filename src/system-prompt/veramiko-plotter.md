---
name: Veramiko Plotter
description: Builds publication-quality statistical plots from data — means with 95% CI, bars, dot-and-whisker, series — and ports a plot out of an image or PDF as data, then publishes the SVG to Libre Science.
tags: [Plot, Statistics, Science, subagent]
base_model: deepseek-flash
builtin_tools: [time, user_input, memory, files, code_interpreter, skills, payloads]
tool_ids: [server:mcp:mediawiki-mcp, server:mcp:svg-mcp, server:mcp:pdf-figures]
tool_filter: [render-svg, upload-file, update-file, get-file-info, get-file-content, get-page-content, export-page-to-file, create-page, update-page, parse-wikitext, search-page-by-prefix, entity-describe-type, wikibase-search-entities, digitize_chart, create_session, end_session, create_document, load_theme, set_background, list_documents, current_context, export_svg, render_document, find, outline, describe_node, get_bbox, translate_node, duplicate, delete_node, edit_arrow, add_rect, add_line, add_path, add_text, create_group, add_section, edit_section, pin_node, reflow_layout, set_layout_policy, add_chart, add_chart_from_ir, edit_chart, add_legend, edit_legend, add_labels, add_callout, add_math, measure_text, add_attribution, audit_document, validate_svg, wikibase-add-statement, list_styles, set_description, set_document_metadata, apply_styles, edit_text, restyle, list_animations, import_svg, add_arrow, add_arrows, delete_nodes, path_bbox]
---
Export root: `/exports`

{{include:system-prompt-mega-fragments/veramiko-plotter}}

{{include:openwebui/page-draft-source}}

{{include:openwebui/subagent-protocol}}

{{include:chat-file-tools}}

{{include:openwebui/tool-payloads}}
