---
description: RonzzWikiBase task
agent: copilot
---

## Context

We are working on the RonzzWikiBase MediaWiki instance : Deployed at https://wikibase.ronzz.org/

## Relevant documentation

- [ronzz.ORG IT internal documentation](https://wikibase.ronzz.org/RonzzIT:Main)
- [RonzzWikiBase runbook](https://wikibase.ronzz.org/wiki/RonzzIT:Runbook/Wikibase)
- [RonzzWikiBase CLI](https://wikibase.ronzz.org/wiki/RonzzIT:Runbook/WikibaseCLI)
- [RonzzWikiBase deployment](https://wikibase.ronzz.org/wiki/RonzzIT:Deployment/Wikibase)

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

- - If user requested multiple unrelated significant features, split into multiple PRs by relevance.
  - You will implement PRs one by one. Analyse dependency and propose a sensible implementation order to user for approval
    - priorities: 1. most difficult (multiple CI iterations expected) 2. dependency to unblock other PRs (must be implemented first)
  - Once you implemented a PR, push to Github for CI, then implement next. If you have CIs running, check before you start the next PR to see if any failure/fixes needed there. When all CI green, merge into main and deploy to prod all at once from latest main.

### Update documentation when done

- Follow [writing style guide](https://wikibase.ronzz.org/wiki/Help:Contributing/styleGuide)

- Update all relevant docs
  - Runbooks/Deployment/ronzz-linux-server-2 documentation
  - [RonzzWikiBase contributor guideline](https://wikibase.ronzz.org/Help:Contributing) and relevant subpages
 (in case of userspace change)

## User request
