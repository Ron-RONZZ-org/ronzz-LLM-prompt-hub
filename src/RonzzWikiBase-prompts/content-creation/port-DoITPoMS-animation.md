## TASK: port DoITPoMS animation(s) into RonzzWikiBase

Port DoITPoMS HTML5 teaching animation(s) to `Animation:` pages.

1 animation per page.

## Inputs

- Source TLP page: {{source_url}} — required. If it is empty, stop and ask; do
  not guess a TLP, an `HTML5/` file, or the target name.
- Target page: `Animation:<TLP>/<Page>` (default: the TLP slug + descriptive name)

## Before you start

DoITPoMS files are self-contained HTML+SVG+JS and are licensed CC BY-NC-SA 4.0,
the wiki's own licence. Keep the provenance comment and the visible attribution;
a port is a derivation.

## 1. Prepare locally (cheap, no browser)

1. Fetch the TLP page and find the interactive document:
   `grep -n '<iframe\|HTML5/\|setAnimDimensions' <page>.html`
   The static chart above the iframe and any commented-out Flash fallback are not
   part of the animation.
2. Download the HTML and every image it uses. Paths are `../imagesT/<name>.jpg`,
   in markup and in script. Read the data arrays too: a load such as
   `picsrcM.src = "../imagesT/p"+imgNum+".jpg"` resolves to the numbers in
   arrays like `expD[n].img` (for the identification test: 1–4, 11–15, 31–34,
   41–44, 51, 55–60, plus the `it000n` intro images). Download all of them into
   `<src>/imagesT/`.
3. Run the porter from the ronzz-wikibase checkout:
   `python3 tools/usertools/port_doitpoms.py --src <dir> --out <dir>/port`
   - Built-in `SPECS` cover the animations already ported.
   - New file: pass `--title`, `--description`, `--viewport`, `--page`,
     `--source-url`; pass `--images <dir>` when the file is not in `SPECS`.
   - If the control set differs from `next/restart/reset` (e.g. `previous`,
     `start`) or the animation has images, add a `SPECS` entry (`controls`,
     `images`) and a unit test — do not hand-edit the output or silence a drift
     error.
   - Viewport: use the TLP page's `<iframe width height>`; when only
     `setAnimDimensions(w,h)` exists, use about `w+20 × h+20`.
4. Static checks only: the provenance names the right TLP page and URL; the
   viewport/description metadata is present; no `../imagesT/` or
   `../../../images/` remains; the file is below `Maxarticlesize` (query
   `get-site-info`; 2 MiB); `ANIMATION_IMAGES` keys cover every runtime image.
   Base64 is the usual reason a port is oversized: the map must carry only
   dynamically loaded files, not static-only ones.

## 2. Publish the draft first

Publish before the browser pass. The live frame carries the production CSP, so
it is the authoritative check; a local file has no CSP and can pass while the
live frame fails.

- `get-page` first; create with content model `text`; if it exists,
  `update-page(latestId=…)` instead of overwriting blind.
- For a page near 2 MiB, create the head then `update-page(operation="append")`
  in chunks, or script `action=edit` with `contentmodel=text&createonly=1`,
  reading the bot password from
  `~/.config/mediawiki-mcp/ronzz-wikibase.json`. Never print or paste the
  secret, and never put a 1.3 MB body inline in a tool call.
- Use the final title directly; the `Animation:` namespace is noindex and not
  searchable, so a brief broken draft is acceptable.

## 3. Verify the live frame (one browser pass, cached Chromium)

Reuse the installed browser. **Never run `npx playwright install` when there is a cached version.** Inspect what
is cached with `npx playwright install --list` (or `ls ~/.cache/ms-playwright`),
and use the `playwright` node module already on the machine — run the script
from a directory whose `node_modules` resolves it (`node -e "require.resolve('playwright')"`
tells you). Write a throwaway script under `~/tmp/` (not in any repo) that:

- `page.goto("https://wikibase.ronzz.org/wiki/Special:AnimationFrame/<subpage>")`;
- fails on any `pageerror` or `console` message of type `error`;
- drives the real UI: start/next/previous/restart, open a popup, move the step
  slider;
- asserts each transition by computed `display`, **not** Playwright
  `isVisible()` — upstream floats collapse the page div to zero height;
- asserts at least one static image and the dynamic method image have
  `naturalWidth > 0`;
- asserts `Object.keys(window.ANIMATION_IMAGES)` covers the runtime names.

Run it with `node <script> <url>`. Do **not** start a local HTTP server or run a
local-file smoke test: it adds a process and skips the CSP that actually
matters. After a fix, `get-page` → `update-page(latestId=…)`, then re-run against
the new `?rev=` URL. One browser pass per iteration; use the static checks for
everything else.

## 4. Structural checks and embed

- rev-pinned frame: HTTP 200, full body, `Cache-Control: public,
  max-age=31536000, immutable`;
- `action=parse` of `{{#animation:<subpage>}}` shows a sandboxed iframe
  (`sandbox="allow-scripts"`, revision pin, expected width/height, caption);
- re-run the porter to a second directory and `diff`/`md5sum` it against the
  live document — a green port is reproducible.

## 5. Docs and delivery

- Update `tools/AGENTS.md`, the porter docstring, and
  `Help:Contributing/animations` when you add a spec or change the transform.
- Run `python3 -m unittest discover -s tools/tests`.
- Report with the user-simulation table: what you did | what you expected |
  what you got | conclusion. Include the page URL, revision, size, and the
  verification commands with their output.

## Example:

https://wikibase.ronzz.org/wiki/Special:AnimationFrame/PolymerBasics/Polymer_identification

## Required tools

- shell
- Playwright access
- media-wiki MCP tools

STOP and signal to user if tools missing and no sound alternatives found or missing source URL.

## Source URL

