---
description: End-to-end issue resolution workflow (Forgejo or GitHub, detected from git remotes)
agent: copilot
---
We are working on issue $1.

## Forge detection (Forgejo or GitHub)

Ronzz.ORG code repos live on **GitHub** (PRs, CI, merges); Forgejo carries
read-only pull mirrors of them - except `ronzz-LLM-prompt-hub` (Forgejo source
of truth, direct pushes). Third-party repos stay on GitHub. Determine the
target before running any remote tooling:

1. Run `git remote -v`.
2. **GitHub** (`gh`) — if a ronzz-owned remote points to
   `github.com/Ron-RONZZ-org/<repo>` **and** the Forgejo repo is a mirror
   (all code repos except `ronzz-LLM-prompt-hub`): push branches, open PRs and
   merge on GitHub. Default branch is protected (PR + green required checks).
3. **Forgejo** (`tea`) — the exception `ronzz-LLM-prompt-hub` (commit+push
   directly to `main`) and Forgejo-only repos such as `ronzz-dotfiles`,
   `ulysse-fetch`, `custom-lego-sets`: push branches, open PRs and manage
   issues there. Never push to a Forgejo repo that is a pull mirror of GitHub.
4. If the request clearly targets the other forge (e.g. external contribution,
   issue on a Forgejo mirror), confirm with the user first.
5. With `tea` in a checkout that has several remotes, pass `-R forgejo` (or
   `-r ronzz-org/<repo>`) when needed so tea does not pick the GitHub mirror.
6. CI still runs on the GitHub mirror (GitHub Actions): keep `gh workflow run`
   for CI regardless of which forge hosts the issue/PR.

| Action | Forgejo (`tea`) | GitHub (`gh`) |
|---|---|---|
| Fetch issue + comments | `tea issue N` | `gh issue view N --comments` |
| List issues | `tea issues` | `gh issue list` |
| Create issue | `tea issues create --title "…" --description "$(cat /tmp/body.md)"` | `gh issue create --title "…" --body-file /tmp/body.md` |
| Create PR | `tea pulls create --title "…" --base main --head <branch> --description "$(cat /tmp/pr-body.md)"` | `gh pr create --title "…" --base main --body-file /tmp/pr-body.md` |
| Labels | `tea labels` | `gh label list` |

Always write issue/PR bodies to a temp file first (never inline markdown in a
shell one-liner). On Forgejo, sub-issue/dependency relationships use the REST
API (`POST /api/v1/repos/{owner}/{repo}/issues/{index}/dependencies` with
`{"depends_on": [<issue-index>]}`); GitHub uses its GraphQL mutations.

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
