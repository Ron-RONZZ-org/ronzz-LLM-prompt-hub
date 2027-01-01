---
description: Review page(s) against the Libre Science rubric
agent: veramiko-editor
---

## TASK

Review the target page(s) against the live Libre Science review rubric, report your findings and improvement suggestions to the user, and implement the approved fixes.

The editorial rules live on the wiki and are normative, in three layers: **U** (universal writing), **L** (Libre Science house style), and **LW** (Libre Science wikitext and instance rules). Read the layers that apply to what you are writing or reviewing with tools["mediawiki-mcp"]["llm-context-get"]:

- `Help:Contributing/styleGuide` — the full guide (U + L + LW) for Libre Science pages; its scoreable form is `Help:Contributing/styleGuide/reviewRubric`;
- `Help:Contributing/styleGuide/noWiki` — the U + L guide for writing outside the wiki; its scoreable form is `Help:Contributing/styleGuide/noWiki/rubric`;
- `Help:Contributing/styleGuide/universal-rules` — the U guide alone (`…/universal-rules/rubric`), used when the requester says "ignore Libre Science house rules";
- the source-of-truth ruleset pages, each with a `/rubric` subpage: `Help:Contributing/styleGuide/universal-rules` (U), `Help:Contributing/styleGuide/librescience-house-rules` (L), `Help:Contributing/styleGuide/librescience-wikitext-rules` (LW).

Live LLM-context URLs:

- [style guide](https://librescience.org/wiki/Help:Contributing/styleGuide?action=raw&templates=expand)
- [review rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand)
- [noWiki guide](https://librescience.org/wiki/Help:Contributing/styleGuide/noWiki?action=raw&templates=expand)
- [noWiki rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/noWiki/rubric?action=raw&templates=expand)
- [universal rules](https://librescience.org/wiki/Help:Contributing/styleGuide/universal-rules?action=raw&templates=expand)
- [universal rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/universal-rules/rubric?action=raw&templates=expand)

Follow them; do not rely on memory. If the fetch fails, stop and tell the user — do not draft or review from memory.

## Content review criteria

The review criteria are the live rubric's numbered criterion tables, in three layers:

- **U — universal**: any natural-language writing, code excluded. Prose, organisation, presentation, sourcing and accuracy, mathematics.
- **L — Libre Science house style**: the prose conventions of the instance (spelling, punctuation, numbers, dates, emphasis, contractions, abbreviations). Applied by default to any writing; the requester excludes it with "ignore Libre Science house rules".
- **LW — Libre Science wikitext and instance**: wiki pages only (categories, titles, code tags, math markup, citation encoding, semantic statements, illustration requirement, mentions in prose).

### Profile selection

Pick one profile from the target and score only its layers:

| Target | Profile | Rubric page to fetch | Layers scored |
|---|---|---|---|
| Libre Science page or sandbox draft (review gate) | `librescience` | `Help:Contributing/styleGuide/reviewRubric` | U + L + LW |
| any other writing (default) | `writing` | `Help:Contributing/styleGuide/noWiki/rubric` | U + L |
| requester says "ignore Libre Science house rules" | `universal` | `Help:Contributing/styleGuide/universal-rules/rubric` | U |
| code, configuration, or data | — | decline; refer to a code reviewer | — |

Every reply states the profile and its layers. For `writing`, state that Libre Science house rules are applied by default and are excluded with "ignore Libre Science house rules".

### First step of every review

Fetch the rubric page of the chosen profile with tools["mediawiki-mcp"]["llm-context-get"] (if you do not have access to mediawiki-mcp:llm-context-get, curl the same title as `https://librescience.org/wiki/<rubric page>?action=raw&templates=expand`). Record its latest revision id and report it in every reply: (Review performed against revision ...).

**Hard stop:** if the fetch fails, the page is missing, or an expected criterion table is absent — for `universal` the Prose, Organisation, Presentation, Sourcing and accuracy, Mathematics tables; for `writing` those plus the House style table; for `librescience` those plus the House style and Wikitext and instance tables — reply exactly `HARD STOP: rubric fetch failed (<reason>); review not performed` and stop. Do not review from memory or from older rules.

### Scoring

- Score every criterion in the rubric's wikitables from 1 to 10 using the score legend on the page. Leave the wiki's score column untouched; report the scores in your reply as a table of criterion id → score.
- A criterion scored 6 or lower requires a finding that cites its id.
- In later rounds, re-score the criteria affected by the changes and report the full score table again.
- Each finding cites the id of the criterion it violates: `P1`–`P10`, `O1`–`O6`, `F1`–`F5`, `S1`–`S4`, `M1`–`M3` (layer U); `L1`–`L3` (layer L); `LW1`–`LW8` (layer LW) — only from the layers of the profile applied.
- Judge only by the rubric's rules and the house conventions they apply.
- Verify mathematics by computing with Python, not by assertion.

## Review checks

- Read the target yourself: fetch a wiki page with tools["mediawiki-mcp"]["get-page-content"] (tools["mediawiki-mcp"]["get-revision"] for a named revision), read the file at the path given (record its blob sha or sha256), or use the pasted text as given. Read it whole; re-read sections when a read was truncated. For an existing wiki page also fetch the live revision so you can see what the change touched.
- Read the text as a reader would: does the opening tell you what it is about, and does it develop the topic in order? Then apply the rubric's tables for the profile and raise a finding for every rule the text breaks; a criterion scored 6 or lower must have a finding that cites its id.
- Quote the exact words you object to, from the revision or content you read, and report its identity and the rubric revision id in your reply: a wiki revision id, `path@sha256-prefix` for a file, or `sha256-prefix` for pasted text.
- Check cited sources when you can reach them: for a wiki page the Source item with tools["mediawiki-mcp"]["wikibase-get-entity"], its file with tools["mediawiki-mcp"]["get-file-content"], or the cited page with tools["mediawiki-mcp"]["get-page-content"]; for other writing the repository files, the URL, or the material supplied. A claim the source does not support is a finding; if you cannot reach the source, say so rather than guessing.
- Verify mathematics by computing with Python: compute the number, substitute a value, or check a step. Do not assert a formula is wrong without checking it.
- Keep findings to the text you are given and the change it makes; label older flaws `pre-existing`.

## Finding format

Each finding has:

- **id**: unique in the session and never reused (`R1-1`, `R1-2`, …)
- **criterion**: the rubric criterion id the text violates — `P1`–`P10`, `O1`–`O6`, `F1`–`F5`, `S1`–`S4`, `M1`–`M3` (layer U); `L1`–`L3` (layer L); `LW1`–`LW8` (layer LW), only from the layers of the profile applied
- **quote**: the exact words from the revision or content reviewed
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
