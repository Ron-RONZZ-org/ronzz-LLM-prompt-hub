---
agent: interactive
---

## TASK: port DoITPoMS animation(s) into RonzzWikiBase

Port DoITPoMS HTML5 teaching animation(s) to `Animation:` pages.

1 animation per page.

## Inputs

- Source TLP page: {{source_url}} — required. If it is empty, stop and ask; do
  not guess a TLP, an `HTML5/` file, or the target name.
- Target page: `Animation:<TLP>/<Page>` (default: the TLP slug + descriptive name)

## Before you start — PROVENANCE

DoITPoMS files are self-contained HTML+SVG+JS and are licensed CC BY-NC-SA 4.0,
the wiki's own licence — the **compatible** source class: a port is a
derivation. Keep the provenance comment and the visible attribution.

{{include:RonzzWikiBase/drawing/animation-provenance}}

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

{{include:RonzzWikiBase/drawing/animation-publish}}

### DoITPoMS-specific checks

- The provenance names the right TLP page and URL.
- No `../imagesT/` or `../../../images/` remains.
- `ANIMATION_IMAGES` keys cover every runtime image. Base64 is the usual reason
  a port is oversized: the map must carry only dynamically loaded files, not
  static-only ones.

## 3. Verify the live frame

{{include:RonzzWikiBase/drawing/animation-validate}}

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

{{include:RonzzWikiBase/drawing/animation-report}}

## Example:

https://wikibase.ronzz.org/wiki/Special:AnimationFrame/PolymerBasics/Polymer_identification

## Required tools

- shell
- Playwright access
- media-wiki MCP tools

STOP and signal to user if tools missing and no sound alternatives found or missing source URL.

## Source URL
