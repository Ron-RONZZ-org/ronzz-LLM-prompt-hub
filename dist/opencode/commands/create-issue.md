---
description: propose one or more issues on the detected forge from user input, ask for approval, then create them
agent: copilot
---
## Forge detection (Forgejo or GitHub)

Ronzz.ORG repos are migrating from GitHub to Forgejo; third-party repos we
contribute to stay on GitHub. Determine the target before running any remote
tooling:

1. Run `git remote -v`.
2. **Forgejo** (`tea`) — if `origin` (or another ronzz-owned remote) points to
   `forgejo.ronzz.org`. Forgejo is the source of truth for ronzz.ORG repos:
   file issues, push branches and open PRs there. Never file issues, push
   branches, or open PRs on the GitHub mirror remote (`github`) unless the user
   explicitly asks for that.
3. **GitHub** (`gh`) — if `origin` / `upstream` points to `github.com`. This
   covers ronzz.ORG repos not yet migrated and third-party upstream repos.
4. If a repo has **both** a Forgejo remote and a GitHub remote, default to
   Forgejo. If the request clearly targets GitHub (e.g. external contribution,
   CI workflow), confirm with the user first.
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

Create issue(s): $1

## Workflow

### 1. Propose issue(s) and request user approval

For each issue you propose, prepare:

| Field | How to determine |
|-------|-----------------|
| **Title** | Short, descriptive, conventional (e.g. "Add dark mode support") |
| **Body** | Structured with context, acceptance criteria, and technical notes. Write to a temp file for the forge's body flag (never inline). |
| **Labels** | Suggest labels that should exist on the repo (e.g. `enhancement`, `bug`, `docs`). List the ones that need creating. |
| **Repo / forge** | Derive from the git remotes (see forge detection). If the user wants another repo, ask which one. |

**Use one `question` call per issue to request user approval. Wait for explicit approval before creating anything.**

### 1.5 Phase large issues with sub-issues

After approval, assess whether an issue is large enough to phase (multiple subsystems, >500 lines changed, independently reviewable chunks, multi-day work). If so, propose a sub-issue breakdown (parent, child phases, ordering) and get approval before creating anything. If the user declines, skip this step.

### 1.6 Create parent issue first, then sub-issues

1. Create the **parent** issue first via the detected forge's CLI.
2. Create each **sub-issue** with its own body (phase goal, diff scope, acceptance criteria).
3. Link each sub-issue to its parent:
   - **GitHub**: GraphQL `addSubIssue` mutation (resolve node IDs first).
   - **Forgejo**: `POST /api/v1/repos/{owner}/{repo}/issues/{index}/dependencies` with `{"depends_on": [<issue-index>]}` (use the tea token or ask the user for a PAT).
4. Report the full hierarchy (parent + sub-issues with URLs and dependency order).

### 2. Ensure labels exist

Check the target forge's label list (`tea labels` / `gh label list`) and create any missing labels with `tea` / `gh` before creating issues.

### 3. Create issue(s)

Write each body to a temp file and pass it to:
- Forgejo: `tea issues create --title "$TITLE" --description "$(cat /tmp/issue-body.md)"` (add `-R forgejo` or `-r <owner>/<repo>` when needed).
- GitHub: `gh issue create --repo "$ORG/$REPO" --title "$TITLE" --body-file /tmp/issue-body.md`.

If creating multiple issues, create them one at a time and report each URL as it is created.

### 4. Report results

Summarise each issue with its URL, note any labels created, and ask if the user wants anything else (milestone, further sub-issues).
