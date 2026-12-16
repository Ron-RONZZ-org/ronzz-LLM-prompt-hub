---
description: approve AI proposed action
agent: copilot
---

Approved. Implement proposal.

## Requirements


- Follow AGENTS.md tool usage, development conventions, workflow, instructions, test coverage requirements
- You should work in an isolated git worktree for code safety. Call the core `opencode_worktree_create` tool (branch-style `name`) to create one if there is not yet a dedicated git worktree, create the feature branch inside it (`git -C <worktree-dir> switch -c <branch>`), and move this session there with `opencode_session_move(directory: "<worktree-dir>")`
- Ask for user approval before committing and PR creation
