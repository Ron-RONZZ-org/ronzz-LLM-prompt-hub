---
description: End-to-end issue resolution workflow (Forgejo or GitHub, detected from git remotes)
agent: copilot
---

We are working on issue $1.

{{include:opencode/forge-detect}}

## Workflow

### Phase 1: Investigate & Propose

1. **Fetch context** with the detected forge's CLI (table above):
   - Issue details, comments, existing proposals

2. **Investigate thoroughly**:
   - Read relevant source files
   - Reproduce the issue if applicable
   - Evaluate any existing proposals — either approve, enhance with reasoning, or reject with counter-proposal

3. **Present findings** to the user:
   - Forge detected (and why)
   - Root cause analysis
   - Proposed solution with rationale
   - Implementation plan (files to touch, approach)
   - Any risks or tradeoffs

4. **Ask for user signoff** — wait for explicit approval before proceeding to Phase 2.

---

### Phase 2: Implement (after user signoff)

5. **Verify branch safety**:
   - Run `git branch --show-current`
   - If on `main` or not on a dedicated feature branch → call the core `opencode_worktree_create` tool with a descriptive branch-style `name` (e.g. `feature/<slug>`; slashes create nested directories). It creates the worktree at a detached `HEAD` and returns its `directory`.
   - Create the feature branch inside the worktree: `git -C <worktree-dir> switch -c <branch>`
   - Move this session into the worktree with `opencode_session_move(directory: "<worktree-dir>")`; verify the new working directory before continuing
   - All subsequent file edits and git operations must happen inside the worktree directory and NOT on the main repo

6. **Implement the solution**:
   - Follow AGENTS.md coding conventions (error discipline, readability, test requirements)

7. **Report results** with summary of changes:
   - What was changed and why
   - Test results
   - Any uncovered issues or deviations from the plan
   - Propose one or multiple commits for your work with conventional commit messages:
     - Group into logical units
     - Mention `#N` in commit messages

8. **Ask for user validation** — wait for explicit approval before proceeding to Phase 3.

---

### Phase 3: Deliver (after user validation)

9. **Commit changes**

10. **Push branch** to the correct remote:
    - Forgejo repos: push to `origin` (Forgejo), never to the `github` mirror
    - GitHub repos: push to the user's fork/remote for the PR target; ask the user if it is not obvious

11. **Create a PR** on the detected forge with a file-based body:
    - Title: descriptive, matches commit scope
    - Body: summary of changes, test results, any notes for reviewer
    - Include `Closes #N` in the body so the issue auto-closes on merge

12. **Remove the worktree** — validate it is clean and its branch is merged into `main` (see `/worktree-delete`), then call the core `opencode_worktree_remove(directory: "<worktree-dir>", force: false)` tool. Removal is immediate (not deferred); only use `force: true` after user confirmation. Delete the merged local branch separately with `git branch -d <branch>` if appropriate.

13. **Report PR URL** to the user and ask them to review on the detected forge (Forgejo or GitHub).

---

Follow all conventions in AGENTS.md.
