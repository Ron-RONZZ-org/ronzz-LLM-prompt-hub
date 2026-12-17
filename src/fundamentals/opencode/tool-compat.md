## Tool compatibility

The shared prompt names tools exactly as registered. In opencode they are native tools (MCP servers are configured with Code Mode off so the names match).

- Where the shared prompt says `execute_code`, use `shell` (or the Code Mode `execute` tool) for computation unless the prompt restricts it. Never use it to emit SVG or write a deliverable when the prompt says an svg-mcp tool writes it.
- When a shared prompt names a slash command (`/illustrate-data`, `/make-mediawiki-plantuml-diagram`, `/svg-ronzzwikibase`), tell the user or calling agent to invoke the corresponding `illustrator`, `plotter`, `interactive`, `animator`, `geogebra`, or `plantuml` agent instead.
- All wiki uploads and publishes use the `mediawiki-mcp_*` tools; the wiki sandbox rules still apply.
- State the export root in the wrapper (`/veramiko`); use it wherever the shared prompt says `<export root>`.
- Where the shared prompt asks the user a question with `ask_user`, use the `question` tool.


- Do not shell into `~/repo/svg-mcp` (or another tool's source tree) to discover tools, CSS or
  signatures: use the registered tools and the documented arguments. Theme classes come from
  `svg-mcp_list_styles(document_id)`; if a tool is missing from your catalog it is not allowed.
