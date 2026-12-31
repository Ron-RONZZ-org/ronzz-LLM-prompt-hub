## Scratch pages and the sandbox

Validation scratch — an embed check, a preview, a layout experiment — never goes on a content page. Use the house sandbox:

- `User:RonzzWikiCowriterAI/Sandbox/<Model>` — a wikitext scratch page for an embed check or a preview (for example `{{#geogebra:…}}` or `{{#animation:…}}`). One subpage per model; overwrite it rather than adding more.
- `GeoGebra:Sandbox/<Name>` — a throwaway GeoGebra command page (content model `text`); preview link `https://librescience.org/wiki/GeoGebra:Sandbox/<Name>`.
- `Animation:Sandbox/<Name>` — a throwaway complete-HTML animation document (content model `text`); preview link `https://librescience.org/wiki/Special:AnimationFrame/Sandbox/<Name>`.

Choose a `<Name>` specific enough that concurrent sessions do not overwrite each other's scratch; overwrite only your own draft on revision.

A deliverable is not scratch: a reusable GeoGebra construction goes to `GeoGebra:<Topic>/<Name>`, an animation to `Animation:<Topic>/<Name>`, and publishing either waits for explicit user approval (see GEOGEBRA APPROVAL / INTERACTIVE APPROVAL). Only validation scratch belongs in a sandbox.

**Never delete a page or an item yourself.** A daily housekeeping job purges sandbox pages (and their sitelinked items) older than seven days. Tell the user the scratch title if a page is not needed.
