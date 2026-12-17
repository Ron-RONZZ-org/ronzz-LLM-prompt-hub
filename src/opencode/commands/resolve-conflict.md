---
description: resolve Git conflicts
agent: copilot
---

{{include:opencode/forge-detect}}
Some/all of your PR branches contain merge conflicts. Use the detected forge CLI (`tea pulls` on Forgejo, `gh pr` on GitHub). Resolve them. If you are ambivalent about how, stop, present the context to user and ask for user input.

The PRs themselves are approved. Once conflicts resolved, merge the PRs into main yourself and close relevant issues.
