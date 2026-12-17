---
description: implement new features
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

## Implementation proposal

$1

## TODOs

- reflect: is the proposal in accordance with project goals & conventions in AGENTS.md ?
  - if you disapprove the proposal, reason to user why and propose better-conforming alternatives
  - if you approve the proposal, propose a solid implementation plan and present it for user approval. Do NOT edit files without user approval.
- when user approves, file an issue on the detected forge to document the feature request, your implementation plan, and start implementing methodically.
- when done, present to user your work and propose one or more commits with conventional message. ASK for user approval before committing
- when user approves, commit, push, merge into main if not on main, and cleanup (temp files you created, merged feature branches, etc.).
