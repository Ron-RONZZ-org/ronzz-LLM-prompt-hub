---
description: List the project's worktrees with the core opencode_worktree_list tool
---

Call `opencode_worktree_list` now and summarize:
- All worktree directories recorded for the project (including the main checkout root)
- For each worktree: current branch (`git -C <dir> branch --show-current`, or detached HEAD) and short status (`git -C <dir> status --short`)

Use `opencode_worktree_list` for discovery. Do NOT use raw `git worktree add`/`git worktree remove`; read-only `git worktree list` is fine to cross-check. Inform the user if `opencode_worktree_list` is unavailable.
