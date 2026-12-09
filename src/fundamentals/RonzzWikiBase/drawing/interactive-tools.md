## TOOL CHOICE — interaction

| The request is | Use |
|---|---|
| open the animation document directly | `browser_navigate` → `https://wikibase.ronzz.org/wiki/Special:AnimationFrame/<page>` |
| read errors and warnings | `browser_console_messages` (level `warning` or `error`) |
| find blocked or external requests | `browser_network_requests` |
| inspect the page structure and get element refs | `browser_snapshot`; `browser_find` for a specific text or regex |
| click, type, hover, select, fill, press a key | `browser_click`, `browser_type`, `browser_hover`, `browser_select_option`, `browser_fill_form`, `browser_press_key` |
| drag an element, or drag on an SVG/canvas surface | `browser_drag` (element to element) or `browser_mouse_down` / `browser_mouse_move_xy` / `browser_mouse_up` |
| see the result | `browser_take_screenshot` (t=0 and after each interaction) |
| assert a value or a DOM state | `browser_evaluate` (return the value or state), `browser_snapshot` (read the rendered text) |
| wait for a transition or a timer | `browser_wait_for` |
| check a smaller viewport | `browser_resize` |
| check reduced motion | `browser_emulate_media({reducedMotion: "reduce"})` |
| inspect or edit the wiki page | `mediawiki-mcp_get-page`, `mediawiki-mcp_create-page`, `mediawiki-mcp_update-page`, `mediawiki-mcp_search-page-by-prefix`, `mediawiki-mcp_parse-wikitext`, `mediawiki-mcp_whoami` |
| the Animator's SVG path | not this model: `render_animation`, `save_animation`, `mediawiki-mcp_upload-file` |

### VALIDATION — direct frame

1. `browser_navigate` to `https://wikibase.ronzz.org/wiki/Special:AnimationFrame/<Topic>/<Name>`.
2. `browser_console_messages({level: "warning"})`. Any `pageerror`, unhandled rejection, or CSP violation is a failure.
3. `browser_network_requests({static: false})`. A request that is not the document itself (or an allowlisted script/style) is a failure; the CSP blocks it and the console names it.
4. `browser_take_screenshot` at t=0. The first frame must read as a still.
5. `browser_evaluate` for the metadata: `document.title`, the description meta, the viewport meta, and the initial state values.
6. Exercise the interaction:
   - click the controls and press their keys (`browser_click`, `browser_press_key`);
   - drag the draggable surface with the mouse tools;
   - after each step, `browser_take_screenshot` and `browser_evaluate` the state it should have changed.
7. `browser_emulate_media({reducedMotion: "reduce"})`, reload, and confirm the figure is still readable (paused or final state).
8. `browser_resize` to the narrowest target width and confirm no control or label is clipped.
9. Fix, `mediawiki-mcp_update-page`, and repeat from step 1 until every check is clean.

### Sandbox and CSP gotchas

- A blocked `fetch`/`img`/font is a **real failure**, not a console detail: the browser logs a CSP violation. Remove the external reference; do not add a CORS workaround.
- `window.open`, `top.location`, `parent.document`, and form submission are blocked. Do not build a "share" or "open" flow around them.
- `alert`/`confirm`/`prompt` are blocked by the sandbox. Use an in-page message.
- A relative `<script src="Lib/foo.js">` resolves under the animation's subpage, not the library page. Use the absolute `/wiki/Special:AnimationFrame/Lib/foo.js` URL or inline the code.
- The direct frame is more permissive than the embed (no opaque origin). If a check passes only on the direct frame and depends on storage or parent access, it will fail in production; remove that dependency.

### When validation fails

- Read the first console error, fix it, and re-run the exact navigation + interaction. Do not stack fixes.
- A `pageerror` usually names the line and the missing function; a CSP violation names the blocked URL and directive.
- If the frame 404s, the page title/namespace is wrong or the page does not exist; `mediawiki-mcp_get-page` it.
- If the frame 403s, the wiki cannot read the page; confirm the namespace and title.
- If the iframe is blank in the embed check but the direct frame works, check the `sandbox`, the `src` revision pin, and the `aspect-ratio` first.
- Never report "validated" after only a screenshot. State what you ran: console clean, network clean, interaction state changed, embed checked.
