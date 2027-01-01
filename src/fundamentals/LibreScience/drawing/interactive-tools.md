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
| inspect or edit the wiki page | `{{tool:mediawiki-mcp:get-page-content}}`, `{{tool:mediawiki-mcp:create-page}}`, `{{tool:mediawiki-mcp:update-page}}`, `{{tool:mediawiki-mcp:search-page-by-prefix}}`, `{{tool:mediawiki-mcp:parse-wikitext}}`, `{{tool:mediawiki-mcp:whoami}}` |
| the Animator's SVG path | not this model: use the Animator for SVG animation export/upload |

### VALIDATION — wiki animation test runner

Validation is **server-side** through the wiki test runner; do **not** drive the
browser tool for every iteration. Use the browser MCP only to debug a failing
case (open the frame, inspect what the runner reported).

1. Write the animation, then write its test manifest **once** with
   `{{tool:mediawiki-mcp:animation-test-set}}`: a small, name-keyed list of
   animation-specific cases (each `{ "name": "…", "steps": [ … ] }`). Steps use
   `click`, `press`, `evaluate` (optional `equals` / `matches` / `notEquals`),
   `waitForMs`, `drag`, `resize`, `emulateMedia`, `reload`, `screenshot`.
   The **baseline checks are implicit** in the runner — never write them:
   HTTP load, `pageerror`, console errors, blocked/failed requests, metadata
   (`<title>`, description, `animation-viewport`), runtime rendered, images
   decoded, first-frame screenshot, reduced-motion reload, narrow viewport.
   Add one case per control/readout the figure exposes (a slider changes its
   state value; play/pause toggles; drag rotates; tabs switch).
2. Run with `{{tool:mediawiki-mcp:animation-test-run}}({page: "Sandbox/<Name>"})`
   (or `{{tool:mediawiki-mcp:animation-create}}`/`{{tool:mediawiki-mcp:animation-update}}` with `runTests=true`).
   It returns `pass`, the baseline results, per-case step results and details.
   A failed case names its case, step, expected/actual, and the last console or
   request errors.
3. Fix the draft page (`{{tool:mediawiki-mcp:get-page-content}}` → `{{tool:mediawiki-mcp:update-page}}`), then re-run
   `animation-test-run`. A green case stays green until your edit touches what
   it covers; you may rerun only the changed cases while iterating, but the
   full manifest must pass before the preview.
4. For a failing case, open
   `https://librescience.org/wiki/Special:AnimationFrame/Sandbox/<Name>?rev=<id>`
   with the browser tools (`browser_navigate`, `browser_evaluate`,
   `browser_console_messages`, `browser_take_screenshot`) to inspect; then fix
   and re-run the runner. Never report "validated" after only a screenshot.
5. Edit the manifest surgically by **case name** with
   `animation-test-set` (`replace`, `append`, `insert` before/after a case
   name, `replace-case`, `set-viewport`), and remove cases with
   `animation-test-remove` (`names` or `all`). Read it with
   `animation-test-get`. Names are the durable key; there are no line numbers.
6. All tests must pass against the latest revision you announce. State the
   runner summary (pass/fail, case count) in the report.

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
- If the frame 404s, the page title/namespace is wrong or the page does not exist; `{{tool:mediawiki-mcp:get-page-content}}` it.
- If the frame 403s, the wiki cannot read the page; confirm the namespace and title.
- If the iframe is blank in the embed check but the direct frame works, check the `sandbox`, the `src` revision pin, and the `aspect-ratio` first.
- Never report "validated" after only a screenshot. State what you ran: console clean, network clean, interaction state changed, embed checked.
