---
description: Review page(s) against the Libre Science rubric
agent: veramiko-editor
---

## TASK

Review the target page(s) against the live Libre Science review rubric, report your findings and improvement suggestions to the user, and implement the approved fixes.

The editorial rules live on the wiki and are normative. Before writing or reviewing, read both live pages with tools["mediawiki-mcp"]["llm-context-get"]:

- `Help:Contributing/styleGuide/reviewRubric` — the numbered criteria and examples; its transclusions expand the current sourcing and maths guidance;
- `Help:Contributing/styleGuide` — the editorial guide and house conventions.

Live LLM-context URLs:

- [review rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand)
- [style guide](https://librescience.org/wiki/Help:Contributing/styleGuide?action=raw&templates=expand)

Follow them; do not rely on memory. If either fetch fails, stop and tell the user — do not draft or review from memory.

## Content review criteria

The review criteria are the live rubric's numbered criterion tables (Prose, Organisation, Sourcing and accuracy, Mathematics) with the score legend; the style guide gives the house conventions they apply.

### First step of every review

Fetch `title=Help:Contributing/styleGuide/reviewRubric` with tools["mediawiki-mcp"]["llm-context-get"] (if you do not have access to mediawiki-mcp:llm-context-get, curl URL https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand). Record its latest revision id and report it in every reply: (Review performed against revision ...).

**Hard stop:** if the fetch fails, the page is missing, or any of the Prose, Organisation, Sourcing and accuracy, Mathematics criterion tables is absent, reply exactly `HARD STOP: rubric fetch failed (<reason>); review not performed` and stop. Do not review from memory or from older rules.

### Scoring

- Score every criterion in the rubric's wikitables from 1 to 10 using the score legend on the page. Leave the wiki's score column untouched; report the scores in your reply as a table of criterion id → score.
- A criterion scored 6 or lower requires a finding that cites its id.
- In later rounds, re-score the criteria affected by the changes and report the full score table again.
- Each finding cites the id of the criterion it violates (`P1`–`P8`, `O1`–`O7`, `S1`–`S5`, `M1`–`M3`).
- Judge only by the rubric's rules and the house conventions they apply.
- Verify mathematics by computing with Python, not by assertion.

## Review checks

- Fetch the draft yourself with tools["mediawiki-mcp"]["get-page"] (tools["mediawiki-mcp"]["get-revision"] for a named revision). Read it whole; re-read sections if a read was truncated. For an existing page also fetch the live revision so you can see what the change touched.
- Read the draft as a reader would: does the lead tell you what the topic is, and does the text develop it in order? Then apply the rubric and raise a finding for every rule the draft breaks; a criterion scored 6 or lower must have a finding that cites its id.
- Quote the exact words you object to, from the revision you read, and report that revision id and the rubric revision id in your reply.
- Check cited sources when you can reach them: the Source item with tools["mediawiki-mcp"]["wikibase-get-entity"], its file with tools["mediawiki-mcp"]["get-file-content"], or the cited page with tools["mediawiki-mcp"]["get-page"]. A claim the source does not support is a finding; if you cannot reach the source, say so rather than guessing.
- Verify mathematics by computing with Python: compute the number, substitute a value, or check a step. Do not assert a formula is wrong without checking it.
- Keep findings to the draft and the text the change touches; label older flaws `pre-existing`.

## Finding format

Each finding has:

- **id**: unique in the session and never reused (`R1-1`, `R1-2`, …)
- **criterion**: the rubric criterion id the draft violates (`P1`–`P8`, `O1`–`O7`, `S1`–`S5`, `M1`–`M3`)
- **quote**: the exact words from the revision reviewed
- **issue**: what is wrong
- **why**: what the reader gets instead
- **direction**: one sentence on how to fix it; the review does not write the replacement text

Mark a flaw that predates the change `pre-existing`.

## PROCEDURE

- Review and locate improvement opportunities against the rubric
- Report back to the user with your findings and improvement suggestions
- On approval, implement the approved changes and report back to the user

## TARGET PAGES

$ARGUMENTS
