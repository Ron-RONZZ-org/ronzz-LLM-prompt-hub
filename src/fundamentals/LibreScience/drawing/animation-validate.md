### One browser pass, cached Chromium

Reuse the installed browser. **Never run `npx playwright install` when there is a cached version.** Inspect what is cached with `npx playwright install --list` (or `ls ~/.cache/ms-playwright`), and use the `playwright` node module already on the machine — run the script from a directory whose `node_modules` resolves it (`node -e "require.resolve('playwright')"` tells you). Write a throwaway script under `/tmp/` (not in any repo).

### What the script must do

- `page.goto("https://librescience.org/wiki/Special:AnimationFrame/<subpage>")`.
- Fail on any `pageerror` or `console` message of type `error`, including a CSP violation.
- Fail on any failed request; the only allowed requests are the document and the pinned library from the allowlisted CDN.
- Assert the runtime the page actually uses: `window.p5` when present, a non-zero canvas/SVG, and every asset decoded — a canvas/p5 image by drawing it once and reading a pixel, an `<img>` by `naturalWidth > 0`.
- Drive the real UI: drag, click, keyboard, sliders, step buttons. Assert the resulting state via `{{tool:playwright:browser_evaluate}}`, not a screenshot alone.
- Set `prefers-reduced-motion` and confirm a readable still.
- Check the embed: `{{#animation:<subpage>}}` must carry `sandbox="allow-scripts"`, a revision-pinned `src`, and an aspect-ratio that fits the content.

### Iterate

After a fix, `get-page-content` → `update-page(latestId=…)`, then re-run against the new `?rev=` URL. One browser pass per iteration; use the static checks for everything else. Do **not** start a local HTTP server or rely on a local-file smoke test — it skips the CSP that matters. Report what you ran: console clean, network clean, interaction state changed, embed checked.
