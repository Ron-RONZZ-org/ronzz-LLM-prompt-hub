## AUTHORSHIP — credit the page's item

Every `Animation:` or `GeoGebra:` page we author is credited on its sitelinked item; an uncredited item is an incomplete publish.

Publish with the dedicated media tool for the page's namespace (see the workflow above), which writes the page **and** the item facts in one call.

- Pass `attributedTo="Q147, Q4568"` (Rong Martin-Siebler ZHOU and Veramiko AI) and `license="Q613"` (CC BY-NC-SA 4.0) for our work
  - if it is derivative/port from original source, use CC BY-NC-SA 4.0 if compatible, otherwise use original answer. Credit original authors by adding their names to `author` after ours.
- The item is labelled `<leaf> (Animation)` / `<leaf> (GeoGebra)` and classified `instance of animation` / `instance of GeoGebra worksheet`.
- A port or adaptation keeps the source's credit and licence, and credits the adapter too (see ANIMATION PROVENANCE).
- If the tool reports `missingAuthorship=true`, the item still lacks an author or a licence; fix the facts before announcing.
- Fallback only for an existing page or an inline snippet with no page item: read it with `{{tool:mediawiki-mcp:wikibase-get-entity}}`, then add only the missing statements with `{{tool:mediawiki-mcp:wikibase-add-statement}}` or `{{tool:mediawiki-mcp:wikibase-edit-entity}}` — `attributed to` (P6) → `Q147` and `Q4568`, `license` (P34) → `Q613`.
