---
description: End-to-end issue resolution workflow (Forgejo or GitHub, detected from git remotes)
agent: copilot
---

We are working on issue $1.

## Phase 0: Detect the forge

Ronzz.ORG repos are migrating from GitHub to Forgejo; third-party repos we
contribute to stay on GitHub. Determine the target before running any remote
tooling:

1. Run `git remote -v`.
2. **Forgejo** (`tea`) — if `origin` (or another ronzz-owned remote) points to
   `forgejo.ronzz.org`. Forgejo is the source of truth for ronzz.ORG repos.
   **Never** file issues, push branches, or open PRs on a GitHub mirror remote
   (`github`) unless the user explicitly asks for that.
3. **GitHub** (`gh`) — if `origin` / `upstream` points to `github.com`. This
   covers ronzz.ORG repos not yet migrated and third-party upstream repos.
4. If a repo has **both** a Forgejo remote and a GitHub remote, default to
   Forgejo. If the request clearly targets GitHub (e.g. external contribution,
   CI workflow), confirm with the user first.
5. With `tea` in a checkout that has several remotes, pass `-R forgejo` (or
   `-r ronzz-org/<repo>`) when needed so tea does not pick the GitHub mirror.

| Action | Forgejo (`tea`) | GitHub (`gh`) |
|---|---|---|
| Fetch issue + comments | `tea issue $1` | `gh issue view $1 --comments` |
| List issues | `tea issues` | `gh issue list` |
| Create PR | `tea pulls create --title "..." --base main --head <branch> --description "$(cat /tmp/pr-body.md)"` | `gh pr create --title "..." --base main --body-file /tmp/pr-body.md` |
| Labels | `tea labels` | `gh label list` |

Always write the PR body to a temp file first (never inline markdown in a
shell one-liner).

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
   - If on `main` or not on a dedicated feature branch → use `worktreeNew` tool to create an isolated worktree
   - set workdirectory to the isolated worktree
   - All subsequent file edits and git operations must happen inside the worktree directory and NOT on repo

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

12. **Run `worktreeDelete <branch>`** — marks the worktree for deferred cleanup (directory stays until next `worktreeCreate`, hence safe).

13. **Report PR URL** to the user and ask them to review on the detected forge (Forgejo or GitHub).

---

Follow all conventions in AGENTS.md.
