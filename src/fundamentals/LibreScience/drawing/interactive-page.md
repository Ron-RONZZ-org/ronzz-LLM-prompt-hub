## ANIMATION PAGE — the wiki contract

An interactive animation is a **complete HTML document** on a wiki page in the `Animation:` namespace (content model `text`). The wiki serves the page verbatim from `Special:AnimationFrame/<page>?rev=<id>` and embeds it as a sandboxed `<iframe>`; adding or editing an animation is a page edit, never a code change or a deploy.

### Page shape

- `<!DOCTYPE html>`, `<html lang="…">`, `<head><meta charset="utf-8">`, one `<title>`, one `<meta name="description" content="…">`, and one `<meta name="animation-viewport" content="720x520">`.
- Inline `<style>` and `<script>`. Images are inline SVG, `data:` URIs, or a `File:` hosted on the wiki (uploaded first — see INTERACTIVE MEDIA).
- No external `<img>`, `<video>`, `<audio>`, font file, stylesheet or script except the wiki's own `Animation:Lib/*.js`, the wiki's own `File:` media, and the allowlisted CDNs.
- No `fetch`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `navigator.sendBeacon`. No forms whose action leaves the frame; no top-level navigation; no popups.
- No `document.cookie`, `localStorage`, `sessionStorage`, `IndexedDB`, or any storage API. The frame is an opaque origin; these either throw or are isolated and are not a place to keep state.
- No `alert`, `confirm`, or `prompt`; the sandbox has no `allow-modals`.
- `eval` is allowed inside the frame; do not rely on it.
- The first frame must read as a complete still, and the page must remain usable when `prefers-reduced-motion: reduce` is set.

### Title and embed

- Page title: `Animation:<Topic>/<Name>` (subpages are enabled; e.g. `Animation:PolymerBasics/Butane_Newman_projection`).
- Embed: `{{#animation:<Topic>/<Name>}}`; `|width=` / `|height=` override the page's `<meta name="animation-viewport">` for one embed.
- The parser pins the revision into the iframe `src` and registers the animation as a parser dependency, so editing the animation purges every article that embeds it.
- Do not upload an HTML animation as a `File:`; it is a page, not a file. The Animator's SVG export/upload path does not apply to this model.

### Size and the frame

- The wiki accepts up to 4000 px per axis; prefer 720×520 for a compact interactive or 1280×720 for a full figure.
- **The frame overlays a 25 px credit bar** at the bottom (`#wb-animation-credit`, fixed position, `author(s) (year) — licence`). Reserve it: leave `padding-bottom: 26px` on the page and size any stage against `100vh − 26px`, not `100vh`, so nothing sits behind the bar.
- The iframe carries `sandbox="allow-scripts allow-popups"`. It has **no `allow-same-origin`**: no cookies, no parent DOM, no credential-bearing requests, no form submission, no top navigation. `allow-popups` exists only for the wiki-injected authorship line's new-tab link; your own code must not open popups.
- `Special:AnimationFrame` sends the production CSP. Treat it as the contract, not a suggestion:

```
default-src 'none'; base-uri 'none'; form-action 'none'; connect-src 'none';
img-src data: <wiki origin> <extra image origins, off by default>;
font-src data:; media-src data:;
script-src 'unsafe-inline' 'unsafe-eval' <wiki origin> <allowed CDNs>;
style-src 'unsafe-inline' <wiki origin> <allowed CDNs>
```

- Consequence: `fetch`/XHR, forms, external fonts, audio, video and third-party image hosts are blocked. Nothing can POST a reader's input anywhere.
- **Images from the wiki are allowed.** A `File:` hosted on the wiki is reachable as an `<img>` / SVG `<image href>` via `https://librescience.org/wiki/Special:Redirect/file/<Name>` (or the root-relative `/wiki/Special:Redirect/file/<Name>`, which resolves to the same origin). Inline small assets as SVG / `data:` URIs; reference a wiki `File:` for a large raster. A Commons / external URL is blocked — to use one, upload the source media to the wiki as a `File:` first (with the source's own licence facts) and reference the wiki URL. Check the file exists first with `{{tool:mediawiki-mcp:get-file-info}}(title="File:<Name>")`; its licence must be compatible with the page (Commons-style CC BY-SA sources need the same licence check as a figure).
- `Animation:Lib/<name>.js` is a real page served as `text/javascript`. Reference it as an absolute wiki URL (`https://librescience.org/wiki/Special:AnimationFrame/Lib/<name>.js`), not a relative path from the animation's subpage. Inline small libraries instead.
- The allowlisted CDNs are `https://cdn.jsdelivr.net` and `https://cdnjs.cloudflare.com`. Pin a version. Prefer a local `Animation:Lib` page for anything the wiki will use repeatedly.

### Authoring with the wiki MCP

The draft lives on `Animation:Sandbox/<Name>` (see INTERACTIVE APPROVAL). These are the post-approval publishing steps for the final page:

- Check first: `{{tool:mediawiki-mcp:get-page-content}}(title="Animation:<Topic>/<Name>")`. If it exists, read it and pass its `latestRevisionId` to `{{tool:mediawiki-mcp:update-page}}`; do not overwrite blind.
- Create: `{{tool:mediawiki-mcp:animation-create}}(page="<Topic>/<Name>", sourcePath="<writer-visible path>", attributedTo="Q147, Q4568", license="Q613", comment=…)` — the page and its item facts in one call; pass `content=<html>` only when no writer-visible draft file exists. Use `{{tool:mediawiki-mcp:create-page}}` only when you deliberately do not want the item.
- **Prefer `sourcePath` for a local draft.** When your client has a writer-visible draft file (opencode: your `/tmp/veramiko/<session-id>/` appears to the writer as `/veramiko/<session-id>/`), keep the HTML at `<draft>/index.html` and pass `sourcePath="<writer-visible path>"` in place of `content`/`source` on {{tool:mediawiki-mcp:animation-create}}, {{tool:mediawiki-mcp:animation-update}}, {{tool:mediawiki-mcp:create-page}} and {{tool:mediawiki-mcp:update-page}} (only one of the two, never both): the server reads the file itself instead of the body travelling through the tool call, and the response echoes `contentSha256` and `contentBytes` of the text written. the {{tool:mediawiki-mcp:get-page-content}} wikitext payload reports the same two fields for the page, so you can verify the save in one call. A saved page is stored with its trailing whitespace trimmed — compare the SHA-256 of the stripped file, not of the raw one.
- Large document: `{{tool:mediawiki-mcp:create-page}}` the first chunk, then `{{tool:mediawiki-mcp:update-page}}(operation="append")` the CSS, the SVG, and the script as separate chunks. Fetch with `{{tool:mediawiki-mcp:get-page-content}}(full=true)` before a whole-page replace; the MCP refuses to shorten a page it could not return whole.
- Targeted edit: `{{tool:mediawiki-mcp:get-page-content}}` → `{{tool:mediawiki-mcp:update-page}}(operation="find-replace", find=…, replaceWith=…, latestId=…)`. This avoids resending the whole document and cannot silently lose the rest of the page.
- Whole-page revision: edit the draft file locally, then `{{tool:mediawiki-mcp:update-page}}(operation="replace", sourcePath="<writer-visible path>", latestId=<latestRevisionId>)`; pass `source=<html>` only when no writer-visible draft file exists.
- Never write the animation into `Main:`, `User:`, or a `File:` page: `Special:AnimationFrame` serves only the `Animation:` namespace.

### Licence and attribution

Publish through the media tool, which writes the page **and** its item facts:

```
{{tool:mediawiki-mcp:animation-create}}(page="<Topic>/<Name>", content=<html>,
    attributedTo="Q147, Q4568", license="Q613", comment=…)
```

For an existing page use `{{tool:mediawiki-mcp:animation-update}}` with the same facts. Pass `source="<Qid>"` / `sourceUrl="<url>"` for a port or inspiration; pass the adapter in `attributedTo` too. The wiki injects the in-frame authorship line from the item, so **do not write an authorship/licence line in the document**. An `Animation:` page is a page, not a file; there is no upload.

For a file upload (Animator SVG mode), own figures are CC BY-NC-SA 4.0 (`Q613`), resolved via `{{tool:mediawiki-mcp:entity-describe-type}}(kind="image-facts")` or `{{tool:mediawiki-mcp:wikibase-search-entities}}`. Page text and file facts are separate.
