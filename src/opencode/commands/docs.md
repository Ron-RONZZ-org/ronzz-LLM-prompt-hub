---
description: update tracking after fix
agent: copilot
---

{{include:opencode/forge-detect}}
Update documentation according to latest project state.

- root AGENTS.md
- module AGENTS.md
- README.md...

If AGENTS.md or README.md don't exist yet, create.

Refer to the templates for structural guidance:

#### Root `AGENTS.md` template

{{include:templates/AGENTS-root-template}}

#### Submodule `AGENTS.md` template

{{include:templates/AGENTS-module-template}}

- for README.md, follow Github community conventions

> do NOT blindly copy the template. Adapt to actual project needs.

If an issue is addressed in this session:
  - close with closing comment, if resolved
  - update with a comment, if progress made
