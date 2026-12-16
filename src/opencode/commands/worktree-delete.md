---
description: Remove a worktree immediately after validating it is clean and its branch is merged (core opencode_worktree_* tools).
---

1. Commit all uncommitted changes on the feature branch.
2. Checkout `main`, merge the feature branch into `main` with a conventional commit message, then push
   - be sure to reference relevant forge issues in commit messages (if any)
   - update issues, if any
3. Call `opencode_worktree_list` to find the worktree directory. Match it to the branch with `git -C <worktree-dir> branch --show-current`.
4. Validate before removing:
   - No uncommitted or untracked changes: `git -C <worktree-dir> status --porcelain` must be empty.
   - Branch fully merged into `main`: `git -C <repo-root> merge-base --is-ancestor <branch> main` (or `git branch --merged main`).
   - If the branch was squash-merged, pull the latest `main` first, then retry.
5. Call `opencode_worktree_remove` with `directory: "<worktree-dir>"` (and `force: false`).
   - The tool requires the `edit` permission for the worktree directory (normal approval flow).
   - If it reports modified/untracked files, do NOT force on your own — ask the user for confirmation first, then re-call with `force: true`.
6. Cleanup note: removal deletes the worktree directory immediately (it is NOT deferred) and does NOT delete branches.
   - After removal, delete the merged local branch if appropriate: `git -C <repo-root> branch -d <branch>` (force-delete only after user confirmation).
7. On success, report: the directory removed, branch status, and remaining worktrees (`opencode_worktree_list`).

**IMPORTANT: Never use `rm -rf` on a worktree directory.** Always use `opencode_worktree_remove` — it refuses modified or untracked files unless `force: true` is passed.

Use the opencode worktree tools (`opencode_worktree_list`, `opencode_worktree_remove`); inform the user if they are unavailable.
