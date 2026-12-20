---
description: investigates merge-readiness of a branch
agent: copilot
---

{{include:opencode/forge-detect}}
# Investigate: Is the branch $1 ready to be PRed into main ?

## TODOs

1. investigate whether the branch
  - fulfill its purpose
    - if claiming to resolve an issue, does it ?
    - if providing new features/tests, is it strictly better than main ?
    - is there any more work that should be added onto the branch ?
  - follows all conventions and code quality/testing requirements in [repo](./AGENTS.md) and [system AGENTS.md](~/.config/opencode/AGENTS.md).
2. report back to human with your recommendation
