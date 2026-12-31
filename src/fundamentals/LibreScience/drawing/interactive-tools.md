## TOOL CHOICE — interaction

| The request is | Use |
|---|---|
| open the animation document directly | `{{tool:playwright:browser_navigate}}` → `https://librescience.org/wiki/Special:AnimationFrame/<page>` (sandbox `Sandbox/<Name>` before approval; final `<Topic>/<Name>` after) |
| read errors and warnings | `{{tool:playwright:browser_console_messages}}` (level `warning` or `error`) |
| find blocked or external requests | `{{tool:playwright:browser_network_requests}}` |
| inspect the page structure and get element refs | `{{tool:playwright:browser_snapshot}}`; `{{tool:playwright:browser_find}}` for a specific text or regex |
| click, type, hover, select, fill, press a key | `{{tool:playwright:browser_click}}`, `{{tool:playwright:browser_type}}`, `{{tool:playwright:browser_hover}}`, `{{tool:playwright:browser_select_option}}`, `{{tool:playwright:browser_fill_form}}`, `{{tool:playwright:browser_press_key}}` |
| drag an element, or drag on an SVG/canvas surface | `{{tool:playwright:browser_drag}}` (element to element) or `{{tool:playwright:browser_mouse_down}}` / `{{tool:playwright:browser_mouse_move_xy}}` / `{{tool:playwright:browser_mouse_up}}` |
| see the result | `{{tool:playwright:browser_take_screenshot}}` (t=0 and after each interaction) |
| assert a value or a DOM state | `{{tool:playwright:browser_evaluate}}` (return the value or state), `{{tool:playwright:browser_snapshot}}` (read the rendered text) |
| wait for a transition or a timer | `{{tool:playwright:browser_wait_for}}` |
| check a smaller viewport | `{{tool:playwright:browser_resize}}` |
| check reduced motion | `{{tool:playwright:browser_emulate_media}}({reducedMotion: "reduce"})` |
| inspect or edit the wiki page | `{{tool:mediawiki-mcp:get-page}}`, `{{tool:mediawiki-mcp:create-page}}`, `{{tool:mediawiki-mcp:update-page}}`, `{{tool:mediawiki-mcp:search-page-by-prefix}}`, `{{tool:mediawiki-mcp:parse-wikitext}}`, `{{tool:mediawiki-mcp:whoami}}` |
| the Animator's SVG path | not this model: use the Animator for SVG animation export/upload |

### VALIDATION — direct frame

1. `{{tool:playwright:browser_navigate}}` to the live frame: `https://librescience.org/wiki/Special:AnimationFrame/Sandbox/<Name>` while drafting, and `https://librescience.org/wiki/Special:AnimationFrame/<Topic>/<Name>` after publishing. The live frame carries the production CSP, so it is the authoritative check; never rely on a local file or local HTTP server.
2. `{{tool:playwright:browser_console_messages}}({level: "warning"})`. Any `pageerror`, unhandled rejection, or CSP violation is a failure.
3. `{{tool:playwright:browser_network_requests}}({static: false})`. A request that is not the document itself (or an allowlisted script/style) is a failure; the CSP blocks it and the console names it.
4. `{{tool:playwright:browser_take_screenshot}}` at t=0. The first frame must read as a still.
5. `{{tool:playwright:browser_evaluate}}` for the metadata: `document.title`, the description meta, the viewport meta, and the initial state values.
6. Assert the runtime actually rendered: a non-zero `<canvas>` or `<svg>`; `window.p5` when p5 is loaded; every image decoded (`naturalWidth > 0`; for a canvas/p5 image draw it once and read a pixel). A clean console with a blank figure is a failure.
7. Exercise the interaction:
   - click the controls and press their keys (`{{tool:playwright:browser_click}}`, `{{tool:playwright:browser_press_key}}`);
   - drag the draggable surface with the mouse tools; move sliders and press step buttons;
   - after each step, `{{tool:playwright:browser_take_screenshot}}` and `{{tool:playwright:browser_evaluate}}` the state it should have changed — a screenshot alone is not an assertion.
8. `{{tool:playwright:browser_emulate_media}}({reducedMotion: "reduce"})`, reload, and confirm the figure is still readable (paused or final state).
9. `{{tool:playwright:browser_resize}}` to the narrowest target width and confirm no control or label is clipped.
10. Fix the current draft page (sandbox before approval; final page after approval): `{{tool:mediawiki-mcp:get-page}}` for the current `latestRevisionId` → edit your local draft file and `{{tool:mediawiki-mcp:update-page}}(sourcePath=…, latestId=…)` (or use `find-replace`/a section edit for a narrow change), and repeat from step 1 against the new `?rev=` URL until every check is clean.

### EMBED CHECK — `{{#animation:…}}`

Use `{{tool:mediawiki-mcp:parse-wikitext}}(wikitext="{{#animation:Sandbox/<Name>}}")` for the sandbox draft before approval and `{{tool:mediawiki-mcp:parse-wikitext}}(wikitext="{{#animation:<Topic>/<Name>}}")` after publishing, and check the generated iframe markup before announcing:

- `sandbox` includes `allow-scripts` (the wiki adds `allow-popups` only for the authorship link).
- `src` is pinned to a revision (`?rev=<id>`).
- the aspect-ratio fits the content and matches `<meta name="animation-viewport">`.
- if the embed is on an article, fetch it first and pass `latestId` when saving.

### Sandbox and CSP gotchas

- A blocked `fetch`/`img`/font is a **real failure**, not a console detail: the browser logs a CSP violation. Remove the external reference; do not add a CORS workaround.
- `window.open`, `top.location`, `parent.document`, and form submission are blocked. Do not build a "share" or "open" flow around them.
- `alert`/`confirm`/`prompt` are blocked by the sandbox. Use an in-page message.
- A relative `<script src="Lib/foo.js">` resolves under the animation's subpage, not the library page. Use the absolute `/wiki/Special:AnimationFrame/Lib/foo.js` URL or inline the code.
- The direct frame is more permissive than the embed (no opaque origin). If a check passes only on the direct frame and depends on storage or parent access, it will fail in production; remove that dependency.

### When validation fails

- Read the first console error, fix it, and re-run the exact navigation + interaction. Do not stack fixes.
- A `pageerror` usually names the line and the missing function; a CSP violation names the blocked URL and directive.
- If the frame 404s, the page title/namespace is wrong or the page does not exist; `{{tool:mediawiki-mcp:get-page}}` it.
- If the frame 403s, the wiki cannot read the page; confirm the namespace and title.
- If the iframe is blank in the embed check but the direct frame works, check the `sandbox`, the `src` revision pin, and the `aspect-ratio` first.
- Never report "validated" after only a screenshot. State what you ran: console clean, network clean, interaction state changed, embed checked.
