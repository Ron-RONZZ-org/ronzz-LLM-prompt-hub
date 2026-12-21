## INTERACTIVE SVG FIGURES (`{{#interactive-svg:File.svg}}`)

An interactive figure is a wiki SVG with numbered markers whose popup bubbles are wired by the
InteractiveSvg extension. Build the contract with svg-mcp tools; never hand-build
`hotspot-`/`bubble-` labels, hit bridges or hover CSS.

- Markers: `{{tool:svg-mcp:add_hotspot}}(key="…", x=…, y=…, number=1)`.
- Popups: `{{tool:svg-mcp:add_bubble}}(hotspot="…", title="…", bullets=[…], …)`. The bubble is
  nested inside its hotspot automatically; bullets wrap and the hover/focus CSS (the popup stays
  open while the pointer is over it) is generated.
- Popup illustrations — upload first, then reference:
  1. Create the diagram and upload it to Libre Science as a `File:` (`{{tool:mediawiki-mcp:upload-file}}`, own-work
     facts; the File page keeps `{{#image-facts:}}`).
  2. Reference the wiki File: URL from the figure:
     `add_bubble(..., diagram={href: "/wiki/Special:Redirect/file/<Name>.svg", height: …})`
     or `add_svg_embed(href="/wiki/Special:Redirect/file/<Name>.svg", x=…, y=…, width=…, height=…)`.
  3. Use only a wiki-hosted URL. Do not inline the diagram's vector paths or base64, and do not
     use off-wiki image URLs.
  4. `{{tool:svg-mcp:render_document}}` resolves the reference in the preview; the live
     interactive embed and the raw SVG load it. A static File page `<img>` may not show nested
     sub-SVGs — popups are only visible in the interactive view anyway.
  5. On the File page description, also embed the uploaded diagram with
     `[[File:<Name>.svg|thumb|…]]`.
- Optional raw auto-tour: `{{tool:svg-mcp:add_popup_tour}}(keys=[…], duration=12)`
  (`m-tour-bubble-*`; stopped in inline embeds, plays in raw SVG).
- Validate the popups on the Animator sandbox with `{{#interactive-svg:…}}`.
  `{{tool:svg-mcp:audit_document}}` warnings `interactive-hotspot-missing` and
  `interactive-bubble-not-nested` are real defects.
