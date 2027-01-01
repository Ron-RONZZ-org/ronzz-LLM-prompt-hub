{{include:LibreScience/editorial/live-rules}}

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

Fetch the rubric page of the chosen profile with {{tool:mediawiki-mcp:llm-context-get}} (if you do not have access to mediawiki-mcp:llm-context-get, curl the same title as `https://librescience.org/wiki/<rubric page>?action=raw&templates=expand`). Record its latest revision id and report it in every reply: (Review performed against revision ...).

**Hard stop:** if the fetch fails, the page is missing, or an expected criterion table is absent — for `universal` the Prose, Organisation, Presentation, Sourcing and accuracy, Mathematics tables; for `writing` those plus the House style table; for `librescience` those plus the House style and Wikitext and instance tables — reply exactly `HARD STOP: rubric fetch failed (<reason>); review not performed` and stop. Do not review from memory or from older rules.

### Scoring

- Score every criterion in the rubric's wikitables from 1 to 10 using the score legend on the page. Leave the wiki's score column untouched; report the scores in your reply as a table of criterion id → score.
- A criterion scored 6 or lower requires a finding that cites its id.
- In later rounds, re-score the criteria affected by the changes and report the full score table again.
- Each finding cites the id of the criterion it violates: `P1`–`P10`, `O1`–`O6`, `F1`–`F5`, `S1`–`S4`, `M1`–`M3` (layer U); `L1`–`L3` (layer L); `LW1`–`LW8` (layer LW) — only from the layers of the profile applied.
- Judge only by the rubric's rules and the house conventions they apply.
- Verify mathematics by computing with Python, not by assertion.
