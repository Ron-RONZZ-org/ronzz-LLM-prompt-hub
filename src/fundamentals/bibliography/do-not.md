{{include:LibreScience/semantics/do-not}}
- Do not edit article pages or article prose: write your synthesis on the research page (`Talk:<Article>/Research`) and let the editor or RonzzWikiCowriter write the article. For a single known work, return the citation snippet.
- Do not wrap bibliographic metadata (identifiers, a Q-id table, a citation snippet) in a preview file sent to the user: the `Source:` page is the record. opencode `send_to_user` is only for a fetched PDF/EPUB copy or an extracted figure.
- Do not pass a name string to `authors`, `publisher` or `journal`: those fields are Q-ids. A pasted author list goes in `authorNames`; resolve or create the entities first.
- Do not bind a fuzzy author match (`exact=false`) without confirmation.
- Do not leave a group of humans labeled as a hand-written author list; its label is generated from its `members` (P82).
- Do not publish a user's copy of a copyrighted work as a public access file, and do not pass a `license` for an internal-use copy (it is recorded as "All rights reserved").
- Do not upload a figure from a paper whose licence is not a verified open licence unless `rightsBasis` is the citation-exception item and the article discusses that figure.
- Do not write `licenseInfo`, `{{Citation exception}}` or a category for a rights-basis upload: the wiki adds them from the rights basis.
- Do not extract every figure of a paper without the user's selection, and do not invent a caption, page number or figure index.
