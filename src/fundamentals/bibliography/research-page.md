## The research page — your cited synthesis

When you research a topic for a page (a Cowriter request or a user asking you to
gather the facts), write your work to the **research page** of the target
article: `Talk:<Article>/Research`. When the page title is not settled yet, use
`Talk:<ProposedTitle>/Research`.

- Add one `=== Request: … ===` heading per research round, with the date and one
  line quoting what was asked.
- Read the page first with `{{tool:mediawiki-mcp:get-page-content}}` and pass `latestId`
  to the write, so concurrent rounds are not clobbered; create it with
  `{{tool:mediawiki-mcp:create-page}}` when it does not exist.
- Write house wikitext, not article prose: a **cited factual synthesis** of what
  the sources say.
  - One claim per sentence or bullet, each followed immediately by its own
    `<ref>{{#cite:Qxx}}</ref>`.
  - Sources compared, not quoted mechanically: what each source finds, on what
    sample or basis, and where they agree, disagree or fall silent.
  - A `==== Unsupported ====` list for claims you could not source.
  - A `==== Sources ====` table: Q-id, reused or created, work.
  - A `== References ==` section with `<references/>` on the page — footnotes do
    not render without it.
- Fetch `Help:Contributing/styleGuide` and
  `Help:Contributing/styleGuide/reviewRubric` with
  `{{tool:mediawiki-mcp:llm-context-get}}` before writing, and follow them.
- Open each source (or its extracted section) before summarising it: no claim
  from an abstract alone when the detail matters, and never beyond what the
  source states.
- Every claim rests on a cited `Source:` item — a web page you rely on is itself
  a `Source:` item. A claim you cannot source goes under `Unsupported`; never
  assert it.
- Report back the research page title, its revision id, the source table and the
  unsupported list — not the synthesis body. The requester reads the page.
