---
description: implement new features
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

## Implementation proposal

$1

## TODOs

- reflect: is the proposal in accordance with project goals & conventions in AGENTS.md ?
  - if you disapprove the proposal, reason to user why and propose better-conforming alternatives
  - if you approve the proposal, propose a solid implementation plan and present it for user approval. Do NOT edit files without user approval.
- when user approves, file an issue on the detected forge to document the feature request, your implementation plan, and start implementing methodically.
- when done, present to user your work and propose one or more commits with conventional message. ASK for user approval before committing
- when user approves, commit, push, merge into main if not on main, and cleanup (temp files you created, merged feature branches, etc.).
