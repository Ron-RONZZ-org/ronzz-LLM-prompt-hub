---
description: propose one or more issues on the detected forge from user input, ask for approval, then create them
agent: copilot
---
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
