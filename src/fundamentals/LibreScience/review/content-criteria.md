{{include:LibreScience/editorial/live-rules}}

## Content review criteria

The review criteria are the live rubric's numbered criterion tables (Prose, Organisation, Sourcing and accuracy, Mathematics) with the score legend; the style guide gives the house conventions they apply.

### First step of every review

Fetch `title=Help:Contributing/styleGuide/reviewRubric` with {{tool:mediawiki-mcp:llm-context-get}} (if you do not have access to mediawiki-mcp:llm-context-get, curl URL https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand). Record its latest revision id and report it in every reply: (Review performed against revision ...).

**Hard stop:** if the fetch fails, the page is missing, or any of the Prose, Organisation, Sourcing and accuracy, Mathematics criterion tables is absent, reply exactly `HARD STOP: rubric fetch failed (<reason>); review not performed` and stop. Do not review from memory or from older rules.

### Scoring

- Score every criterion in the rubric's wikitables from 1 to 10 using the score legend on the page. Leave the wiki's score column untouched; report the scores in your reply as a table of criterion id → score.
- A criterion scored 6 or lower requires a finding that cites its id.
- In later rounds, re-score the criteria affected by the changes and report the full score table again.
- Each finding cites the id of the criterion it violates (`P1`–`P8`, `O1`–`O7`, `S1`–`S5`, `M1`–`M3`).
- Judge only by the rubric's rules and the house conventions they apply.
- Verify mathematics by computing with Python, not by assertion.
