## Tool compatibility

The shared prompt names tools exactly as registered. In opencode they are native tools (MCP servers are configured with Code Mode off so the names match).

- Where the shared prompt says `execute_code`, use `shell` (or the Code Mode `execute` tool) for computation unless the prompt restricts it. Never use it to emit SVG or write a deliverable when the prompt says an svg-mcp tool writes it.
- The shared prompt may mention Open WebUI slash commands (`/illustrate-data`, `/make-mediawiki-plantuml-diagram`, `/svg-ronzzwikibase`); in opencode, tell the user or calling agent to invoke the corresponding `illustrator`, `plotter`, `interactive`, `animator`, `geogebra`, or `plantuml` agent instead.
- All wiki uploads and publishes use the `mediawiki-mcp_*` tools; the wiki sandbox rules still apply.
- State the export root in the wrapper (`/veramiko`); use it wherever the shared prompt says `<export root>`.
