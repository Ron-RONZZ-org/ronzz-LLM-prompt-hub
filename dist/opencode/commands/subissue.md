---
description: approve plan and instruct agent to work through large diff systematically via forge sub-issues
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

Approved. Now:

- Break your plan down by logical group
  - e.g., by feature, by file path
  - create one sub-issue per logical group on the detected forge to document detailed implementation plan
    - subissue goal, diff (what file), acceptance criteria
- implement systematically subissue by subissue. For each subissue:
  - run relevant tests to validate changes (not full-suite, just relevant ones for efficiency)
  - make one commit after test validation with conventional git commit message
- run one final, more comprehensive test to validate that the parent issue is fully resolved.
- PR into main and report back to user
