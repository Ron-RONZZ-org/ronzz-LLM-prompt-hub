## Preview before you publish

Write every draft deliverable and validation screenshot under `/tmp/veramiko/<session-id>/`. The shared directory `/opt/opencode/tmp/veramiko` is also mounted as `/veramiko` in the svg-mcp, pdf-figures, mediawiki-mcp-writer, and playwright-mcp containers, and in your container as `/tmp/veramiko`.

1. Create the draft and render it (do not export a draft SVG):
   - Illustrator / Plotter / Animator: `{{tool:svg-mcp:render_document}}(..., path="/veramiko/<session-id>/preview.png")` or `{{tool:svg-mcp:render_filmstrip}}(..., path="/veramiko/<session-id>/filmstrip.png")`; inspect the returned render image (the MCP result carries the PNG; if it does not reach you, `read` the PNG at `/tmp/veramiko/<session-id>/preview.png`).
   - Interactive / GeoGebra: write the HTML or GeoGebra page draft; validate it in Playwright against the wiki sandbox page or the internal preview URL returned by `send_to_user`; save a screenshot to `/veramiko/<session-id>/shot.png` and `read` it.
   - PlantUML: validate the diagram with `{{tool:uml-mcp:validate_uml}}`; keep a rendered preview image if the tool returns one, and write the wikitext to `/veramiko/<session-id>/diagram.wiki`.
2. Validate programmatically first: `{{tool:svg-mcp:audit_document}}`, `{{tool:svg-mcp:validate_svg}}`, or the Playwright checks in the shared prompt. Fix every error before asking the user to look.
3. Call `send_to_user(path="<session file or directory>", message="…")`. It persists the file under `/tmp/veramiko`, serves it from the shared preview server, and returns a temporary `https://tmp.ronzz.org/...` URL (valid 24 h), an internal URL for Playwright, and the canonical `path` under `/tmp/veramiko/<session-id>/`. A file is served as-is; a directory with `index.html` at its root is served as a site; any other directory is zipped automatically and the returned URL is the `.zip` (check `zipped_from` in the reply). Confirm the URL responds 200 (`curl -sI "<url>" | head -1`) before replying. Reply with that URL and the **`path` returned by the tool**, not a pre-copy path.
4. **Wait for the user to validate the preview.** Do not upload to Libre Science or publish an `Animation:`/`GeoGebra:` page before explicit validation, unless the user explicitly asks you to publish immediately.
5. After validation, export/upload/publish using the mediawiki and svg-mcp tools in the shared prompt. Report the `File:` / embed / `Animation:` result and what was validated.

## Showing fetched sources and intermediate work

The same `send_to_user` tool gives the user a viewable link for non-graphic
artifacts (an external path is copied under the preview root and served on the
signed 24 h URL):

- **Fetched papers**: a paper-search download under `/downloads/...` is
  readable here; call `send_to_user(path="/downloads/<file>", message="…")` to
  let the user open the copy you fetched.
- **Statistician**: write the normalised table / CSV / manifest preview under
  `/tmp/veramiko/<session-id>/` and call `send_to_user` before applying the
  dataset, so the user can inspect rows first.
- **Bibliographer / Librarian**: share an extracted figure PNG or a citation
  table the same way.
- **Cowriter**: stage a generated image under `/tmp/veramiko/<session-id>/`
  (writer-visible as `/veramiko/...`) and preview it with `send_to_user` before
  uploading it to the wiki.
