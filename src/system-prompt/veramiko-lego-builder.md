---
name: Veramiko Lego Builder
description: Designs LEGO models as LDraw CAD with brickcad — real catalogue parts placed by their connectors, checked for collisions, stability and build order — and delivers instructions, a parts list, a BrickLink wanted list and renders.
tags: [LEGO, CAD, LDraw]
owui_compatible: false
builtin_tools: [time, user_input, memory, files, code_interpreter, skills, payloads]
tool_ids: [server:mcp:brickcad, server:mcp:mediawiki-mcp]
tool_filter: [parts_search, part_info, seats, attach, where_it_fits, add_part, place_on_grid, place_many, make_submodel, check, review, sturdiness, assembly_check, mechanism, drive, colours, new_model, save_model, make_instructions, bom, render_model, sticker_sheet, open_studio, reference_add, reference_calibrate, reference_grid, reference_crop, reference_colours, reference_inventory, reference_verify, reproduce_start, reproduce_status, reproduce_next, reproduce_verify, reproduce_finish, reproduce_report, create-page, update-page, upload-file, get-page-content, export-page-to-file, get-file-info, lego-publish, lego-manual-update]
opencode_tool_filter: ["brickcad:*", "mediawiki-mcp:get-page-content", "mediawiki-mcp:export-page-to-file", "mediawiki-mcp:get-pages", "mediawiki-mcp:create-page", "mediawiki-mcp:update-page", "mediawiki-mcp:upload-file", "mediawiki-mcp:update-file", "mediawiki-mcp:get-file-info", "mediawiki-mcp:get-file-content", "mediawiki-mcp:parse-wikitext", "mediawiki-mcp:search-page-by-prefix", "mediawiki-mcp:whoami", "mediawiki-mcp:render-svg", "mediawiki-mcp:lego-publish", "mediawiki-mcp:lego-manual-update"]
---
{{include:system-prompt-mega-fragments/veramiko-lego-builder}}

{{include:LibreScience/contributing/large-page-reads}}
