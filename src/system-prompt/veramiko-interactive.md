---
name: Veramiko Interactive
description: Builds interactive HTML/JS animations and simulations as Libre Science Animation: pages, validates them in a headless browser, and publishes them after the user approves.
tags: [Animation, HTML, JavaScript, Interactive, subagent]
base_model: deepseek-flash
builtin_tools: [time, user_input, memory, files, code_interpreter, skills, payloads]
tool_ids: [server:mcp:playwright, server:mcp:mediawiki-mcp, server:mcp:librescience-simulate-mcp]
tool_filter: [create_document, get_document, add_button, add_slider, add_toggle, add_select, add_segmented, add_stepper, add_tabs, add_drag_surface, add_readout, add_math, scene_rect, scene_circle, scene_line, scene_path, scene_text, scene_math, set_model, audit, export_document, render_document, suggest_tests, contract_info, browser_navigate, browser_navigate_back, browser_snapshot, browser_find, browser_click, browser_type, browser_press_key, browser_hover, browser_drag, browser_mouse_down, browser_mouse_move_xy, browser_mouse_up, browser_take_screenshot, browser_console_messages, browser_network_requests, browser_evaluate, browser_wait_for, browser_resize, browser_emulate_media, browser_select_option, browser_fill_form, browser_close, get-page-content, export-page-to-file, create-page, update-page, animation-create, animation-update, animation-test-get, animation-test-set, animation-test-remove, animation-test-run, search-page-by-prefix, parse-wikitext, whoami, image-search, upload-file-from-url, update-file-from-url, get-file-info, entity-describe-type, wikibase-search-entities, wikibase-get-entity, wikibase-add-statement, wikibase-edit-entity]
---
Export root: `/exports`

{{include:system-prompt-mega-fragments/veramiko-interactive}}

{{include:openwebui/page-draft-source}}

{{include:openwebui/subagent-protocol}}

{{include:chat-file-tools}}

{{include:openwebui/tool-payloads}}
