### Static checks before publishing

- Provenance and attribution are present (see the source class).
- The page is a complete HTML document: `<!DOCTYPE html>`, `<html lang="…">`, `<head><meta charset="utf-8">`, one `<title>`, one `<meta name="description">`, one `<meta name="animation-viewport" content="WxH">` that matches the figure.
- Inline CSS/JS; images as `data:` URIs; no `http(s)://` image, font or media; no `fetch`, XHR, WebSocket, storage, forms, popups or top navigation.
- If a library is used, it is pinned to one version from the allowlisted CDN (`https://cdn.jsdelivr.net` or `https://cdnjs.cloudflare.com`); p5 pages use 1.11.10. Do not load a second graphics library.
- The file is below `Maxarticlesize` (`get-site-info`; 2 MiB). Prefer under 200 KB; a large inlined-asset page may exceed it.
- Every documented control changes the documented state; the first frame reads as a complete still.

### Publish before the browser pass

The live frame carries the production CSP, so it is the authoritative check; a local file has no CSP and can pass while the live frame fails.

- `get-page` first; create with content model `text`; if it exists, `update-page(latestId=…)` instead of overwriting blind.
- Large page: create the head then `update-page(operation="append")` in chunks, or script `action=edit` with `contentmodel=text&createonly=1`, reading the bot password from `~/.config/mediawiki-mcp/ronzz-wikibase.json`. Never print or paste the secret, and never put a large body inline in a tool call.
- Use the final title `Animation:<Topic>/<Name>` directly; the namespace is noindex and not searchable, so a brief broken draft is acceptable.
- `Animation:Lib/<name>.js` is the shared-library page; reference it by absolute wiki URL, not a relative path.
