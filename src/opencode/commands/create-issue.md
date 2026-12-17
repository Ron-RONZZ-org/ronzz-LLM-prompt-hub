---
description: propose one or more issues on the detected forge from user input, ask for approval, then create them
agent: copilot
---

{{include:opencode/forge-detect}}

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
