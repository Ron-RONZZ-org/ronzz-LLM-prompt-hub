## Image facts on upload

`{{tool:mediawiki-mcp:upload-file}}` / `{{tool:mediawiki-mcp:upload-file-from-url}}` accept the image's semantic facts; on this wiki they create or reuse the sitelinked `image`-class item, so the `File:` page renders them.

- `license` — the licence item's Q-id. Get the wiki's label → Q-id map from `{{tool:mediawiki-mcp:embeddable-describe-entity-type}}(kind="image-facts")`; `{{tool:mediawiki-mcp:wikibase-search-entities}}` is the fallback. Never invent a Q-id.
- `authorEntity` — one or more author Q-ids (comma/semicolon-separated), each written as an `attributed to` (P6) statement. Our own figures use `Q147` (Rong Martin-Siebler ZHOU) and `Q4568` (Veramiko AI).
- `author` — free-text attribution, only for an external author (e.g. a Commons upload) with no local item.
- `description` — a short description.
- `licenseInfo` — attribution or terms text the licence requires.
- `sourceUrl` — **only** for an image that came from an external source (web page, repository, Commons `File:` page). Omit it for a figure you generated: the `File:` page is its origin.
- `rightsBasis` — the legal ground for a non-free reproduction (citation exception, author permission, own work). The wiki adds the notice and the default license info.
- **Revision**: `{{tool:mediawiki-mcp:update-file}}` / `{{tool:mediawiki-mcp:update-file-from-url}}` replace the facts you pass and keep blank ones; `factsOnly: true` changes facts without new bytes; `clear: [...]` removes a fact.
- **File page**: append `{{#image-facts:}}` to the page text; it renders Licensing and Attribution from the item's statements.
- **Commons**: `{{tool:mediawiki-mcp:image-search}}` → `{{tool:mediawiki-mcp:upload-file-from-url}}`, passing the returned licence/author/credit and the Commons file-page URL as `sourceUrl`.
