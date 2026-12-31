---
description: LibreScience task
---

## Context

We are working on the Libre Science MediaWiki instance : Deployed at https://librescience.org/

## Relevant documentation

- [ronzz.ORG IT internal documentation](https://librescience.org/RonzzIT:Main)
- [Libre Science runbook](https://librescience.org/wiki/RonzzIT:Runbook/Wikibase)
- [Libre Science CLI](https://librescience.org/wiki/RonzzIT:Runbook/WikibaseCLI)
- [Libre Science deployment](https://librescience.org/wiki/RonzzIT:Deployment/Wikibase)

## ssh access to prod server

```
ssh ronzz-linux-server-2
```
Explain your intention/action plan and ask for user permission before you modify anything on prod.

## Requirements

- PLAN first, ask for user approval before any edit

- offer to deploy to production server when CI all green. Reminder: ASK for user approval

- Follow AGENTS.md conventions

- If user request confuses you (mentioning something that could refer to multiple things, making a request on a false premise), STOP. Explain to user that you are confused and why, and request user to clarify.

- If you make UX changes, must respect existing theme/style. Any new additions (buttons, infostring, etc.) should reuse available primitives if applicable and integrate into existing UX.

- - **Multiple PRs per repository are allowed.**
- **Large, self-contained issue/feature → its own dedicated PR**
- **Small fixes → batch them into one PR.** Typos, tiny bugs, lint/cleanup and trivial follow-ups belong in a single grouped PR; do not open a PR for every few-line change.
- Link the PR to relevant issues
- When you have finished a PR, push it to trigger CI, then continue onto the next PR.

### Update documentation when done

- Follow Follow the Libre Science editorial rules, published live on the wiki:

The editorial rules live on the wiki and are normative. Before writing or reviewing, read both live pages with tools["mediawiki-mcp"]["llm-context-get"]:

- `Help:Contributing/styleGuide/reviewRubric` — the numbered criteria and examples; its transclusions expand the current sourcing and maths guidance;
- `Help:Contributing/styleGuide` — the editorial guide and house conventions.

Live LLM-context URLs:

- [review rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand)
- [style guide](https://librescience.org/wiki/Help:Contributing/styleGuide?action=raw&templates=expand)

Follow them; do not rely on memory. If either fetch fails, stop and tell the user — do not draft or review from memory.

- Update all relevant docs
  - Runbooks/Deployment/ronzz-linux-server-2 documentation
  - [Libre Science contributor guideline](https://librescience.org/Help:Contributing) and relevant subpages
 (in case of userspace change)

## User request
