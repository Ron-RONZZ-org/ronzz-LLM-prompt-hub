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
