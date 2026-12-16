---
description: Create an isolated git worktree with the core opencode_worktree_create tool (no terminal/session is spawned).
agent: gitmaster
---

Call the `opencode_worktree_create` tool NOW to create an isolated git worktree.

- Name: use a descriptive, path-safe name derived from the purpose: "$ARGUMENTS" (for example `feature/my-feature`; slashes create nested directories).
- Base: the new worktree starts at the current `HEAD` — check the base before creating.
- The core tool creates the worktree with a detached `HEAD`; create the feature branch inside it:
  `git -C <worktree-directory> switch -c <branch-name>`
- Do NOT run raw `git worktree add` bash — use `opencode_worktree_create` only.

After creating, briefly report: the worktree directory returned by the tool, the branch to use, and that the user can open a session in that directory (or move this session there with `opencode_session_move`). No new terminal or session is spawned automatically.
