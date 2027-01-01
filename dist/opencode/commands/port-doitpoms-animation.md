---
description: port DoITPoMS animation
agent: interactive
---

## TASK: port DoITPoMS animation(s) into Libre Science

Port DoITPoMS HTML5 teaching animation(s) to `Animation:` pages.

1 animation per page.

## Inputs

- Source TLP page: $ARGUMENTS — required. If it is empty, stop and ask; do
  not guess a TLP, an `HTML5/` file, or the target name.
- Target page: `Animation:<TLP>/<Page>` (default: the TLP slug + descriptive name)

## Before you start — PROVENANCE

DoITPoMS files are self-contained HTML+SVG+JS and are licensed CC BY-NC-SA 4.0,
the wiki's own licence — the **compatible** source class: a port is a
derivation. Keep the provenance comment and the visible attribution.

### Sources

- Ideally, do NOT build from blank: look online for animations you can port directly 1st
- If none, look for inspirations that you can derive/be inspired
- Build from sketch as last resort

| Source | Rule |
|---|---|
| Licence-compatible source (e.g. CC BY-NC-SA 4.0, the wiki's licence) | A port is a **derivation**. Record the source and its licence in the item facts (`source`/`sourceUrl`/`license`); the result stays under the same or a compatible licence. |
| Incompatible / proprietary (all rights reserved) | Do **not** copy everything, **reimplement the idea better independently**, and record the original as an inspiration (`sourceUrl` + `author` note) in the item. |
| Your own original figure (including one built from a request) | **Own work**. No third-party licence; use `Q613` (CC BY-NC-SA 4.0) for a file upload. |

### Provenance

- Record provenance through the MCP item facts (`author`, `source`, `sourceUrl`, `year`, `license`), not in the document.
  - when we made significant modifications, our names come before original authors in `author`. Use "Additional license information" to explain the derivative-original relationship.
- **Do not hand-write a provenance comment or a visible authorship/licence line**: the wiki injects the authorship line in-frame and the provenance comment into `action=raw` output from those facts.

### Assets

- Assets must be own work or from a licence-compatible corpus (public domain, CC0, CC BY, CC BY-NC or CC BY-NC-SA). Record the corpus, its URL, licence and attribution; keep any ShareAlike. ShareAlike licences incompatible with the wiki's licence (e.g. CC BY-SA) are not compatible.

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

## 2. Publish

### Static checks before publishing

- Provenance and attribution are present (see the source class).
- The page is a complete HTML document: `<!DOCTYPE html>`, `<html lang="…">`, `<head><meta charset="utf-8">`, one `<title>`, one `<meta name="description">`, one `<meta name="animation-viewport" content="WxH">` that matches the figure.
- Inline CSS/JS; images as `data:` URIs; no `http(s)://` image, font or media; no `fetch`, XHR, WebSocket, storage, forms, popups or top navigation.
- If a library is used, it is pinned to one version from the allowlisted CDN (`https://cdn.jsdelivr.net` or `https://cdnjs.cloudflare.com`); p5 pages use 1.11.10. Do not load a second graphics library.
- The file is below `Maxarticlesize` (`get-site-info`; 2 MiB). Prefer under 200 KB; a large inlined-asset page may exceed it.
- Every documented control changes the documented state; the first frame reads as a complete still.
- Publish from the draft file with `sourcePath="<writer-visible path>"` (opencode: `/veramiko/<session-id>/index.html`, the writer's view of your `/tmp/veramiko/<session-id>/`); the response echoes `contentSha256` / `contentBytes`, matching the SHA-256 of the file with trailing whitespace stripped — the wiki trims it on save.

### Browser pass on the sandbox

The live frame carries the production CSP, so it is the authoritative check; a local file has no CSP and can pass while the live frame fails. Do the browser pass on the sandbox draft, not the final page.

- `get-page-content` first; create with content model `text`; if it exists, edit your local draft file and `update-page(sourcePath=…, latestId=…)` instead of overwriting blind.
- Large page: keep the complete draft in one local file and upload it with `sourcePath`; create the head then `update-page(operation="append")` in chunks only when no writer-visible draft file is available. Never put a large body inline in a tool call.
- Use `Animation:Sandbox/<Name>` for the draft, the browser pass, and the user-approval preview. Publish to the final `Animation:<Topic>/<Name>` only after explicit user approval; noindex is not a substitute for approval.
- `Animation:Lib/<name>.js` is the shared-library page; reference it by absolute wiki URL, not a relative path.

### DoITPoMS-specific checks

- The provenance names the right TLP page and URL.
- No `../imagesT/` or `../../../images/` remains.
- `ANIMATION_IMAGES` keys cover every runtime image. Base64 is the usual reason
  a port is oversized: the map must carry only dynamically loaded files, not
  static-only ones.

## 3. Verify the live frame

### One browser pass, cached Chromium

Reuse the installed browser. **Never run `npx playwright install` when there is a cached version.** Inspect what is cached with `npx playwright install --list` (or `ls ~/.cache/ms-playwright`), and use the `playwright` node module already on the machine — run the script from a directory whose `node_modules` resolves it (`node -e "require.resolve('playwright')"` tells you). Write a throwaway script under `/tmp/` (not in any repo).

### What the script must do

- `page.goto("https://librescience.org/wiki/Special:AnimationFrame/<subpage>")`.
- Fail on any `pageerror` or `console` message of type `error`, including a CSP violation.
- Fail on any failed request; the only allowed requests are the document and the pinned library from the allowlisted CDN.
- Assert the runtime the page actually uses: `window.p5` when present, a non-zero canvas/SVG, and every asset decoded — a canvas/p5 image by drawing it once and reading a pixel, an `<img>` by `naturalWidth > 0`.
- Drive the real UI: drag, click, keyboard, sliders, step buttons. Assert the resulting state via `tools["playwright"]["browser_evaluate"]`, not a screenshot alone.
- Set `prefers-reduced-motion` and confirm a readable still.
- Check the embed: `{{#animation:<subpage>}}` must carry `sandbox="allow-scripts"`, a revision-pinned `src`, and an aspect-ratio that fits the content.

### Iterate

After a fix, `get-page-content` → `update-page(latestId=…)`, then re-run against the new `?rev=` URL. One browser pass per iteration; use the static checks for everything else. Do **not** start a local HTTP server or rely on a local-file smoke test — it skips the CSP that matters. Report what you ran: console clean, network clean, interaction state changed, embed checked.

### DoITPoMS-specific assertions

- Drive start/next/previous/restart, open a popup, move the step slider.
- Assert each transition by computed `display`, **not** Playwright `isVisible()`
  — upstream floats collapse the page div to zero height.
- Assert at least one static image and the dynamic method image have
  `naturalWidth > 0`.
- Assert `Object.keys(window.ANIMATION_IMAGES)` covers the runtime names.

## 4. Docs and delivery

- Update `tools/AGENTS.md`, the porter docstring, and
  `Help:Contributing/animations` when you add a spec or change the transform.
- Run `python3 -m unittest discover -s tools/tests`.

## 5. Report back to user

### Report table

Report back with a table and no essay:

| Animation / figure | Page or file | Embed / link | Licence / provenance |
|---|---|---|---|
| … | `Animation:…` | `{{#animation:…}}` | own work / CC BY-NC-SA / … |

Add one short remark for anything worth flagging: the mechanism chosen, the asset corpus, a figure you deliberately did not port, or a validation you could not run...

## Example:

https://librescience.org/wiki/Special:AnimationFrame/PolymerBasics/Polymer_identification

## Required tools

- shell
- Playwright access
- media-wiki MCP tools

STOP and signal to user if tools missing and no sound alternatives found or missing source URL.

## Source URL
