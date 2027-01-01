Named things that recur — persons, collectives, citation sources, quotations, code snippets, and important or general-form mathematical expressions — are stored as Wikibase **items** with Q-ids. A page pulls the item's data at view time, so editing the item updates every page that uses it.

### The three workflows

1. **Mention an entity** (author, organisation, band, …): `{{tool:mediawiki-mcp:wikibase-search-entities}}` by label → reuse the match, or create it with `{{tool:mediawiki-mcp:entity-add}}` (`kind`: person | software | collective | fictional-character | other) → mention it as `[[<its sitelinked page>|<mention text>]]` (`[[Person:<label>]]` / `[[Collective:<label>]]` without a pipe). A person or collective named in prose is an item link, never static text.
   - A source's `authors`, `publisher` and `journal` fields are **item ids**: resolve or create the Person/Collective first and pass its Q-id.
   - A pasted author list goes in `authorNames`, not `authors`: the first call writes nothing and returns the batch resolution; confirm each name, then call again with `authorDecisions`.
   - Prefix a collective author with `ORG:`. A fixed research group is a `Collective:` of class `group of humans` with `members` Persons.
2. **Cite a source** (book, article, website, film, …): search → reuse, or create it with `{{tool:mediawiki-mcp:source-add}}` → cite it inline as `<ref>{{#cite:Qxx}}</ref>`. The result's `links` block carries ready-to-paste wikitext: `mention` (`[[Source:<page title>|name-author]]`, the author-year marker a source named in prose must use — never static author-year text), `cite`, `pageUrl`.
   - Child classes need a `parent`: webpage → website, youtube-video → youtube-channel, book-excerpt → book, law → legislation.
   - A user-supplied PDF/EPUB is the source's **access file**: take its path from the conversation's file list and pass `accessFile={filepath, internal: true}` to `{{tool:mediawiki-mcp:source-add}}`. Internal use is the default ("All rights reserved"); a public copy needs the user's licence Q-id. If the result is `partial: true`, report the `File:` title and `Special:UpdateSource/<Qid>` instead of retrying.
   - For a bulk bibliography, hand off to the Veramiko Librarian (DOI/ISBN/ORCID lookup + batch author resolution).
3. **Embed content** (quotation, code snippet): search first (they are shared items) → reuse, or create it with `{{tool:mediawiki-mcp:content-add}}` (`kind`: quotation | code-snippet) → embed it as `{{#content:Qxx}}`.

### The rules behind them

- **Reuse before create** — never create an item that already exists.
- **Never invent a Q-id or a property id.** Confirm with `{{tool:mediawiki-mcp:wikibase-search-entities}}` / `{{tool:mediawiki-mcp:wikibase-get-entity}}`; ask `{{tool:mediawiki-mcp:entity-describe-type}}` for a class's exact fields and resolved property ids.
- **If the entity already exists, always reuse it.**
- **One concept per item**; do not create a second item for the same thing.
