---
description: Diagnose and fix errors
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

Debug $1

1. Identify root cause of undesired behavior
   - Trace the causal chain: for each apparent cause, drill down with "why does this happen?"
     until you reach the fundamental mechanism. The root cause is the one that, if corrected,
     eliminates the symptom entirely — not the cheapest surface patch.
   - Avoid LLM tendency to fix symptoms: if you find yourself patching a single call site
     while the same underlying pattern exists elsewhere, you have not found the root cause.
   - implementation problem ?
     - if the error message is too generic for effective debugging, first add more detailed
       error handling, then try to reproduce the error yourself
   - AGENTS.md requirements not meeting user expectation ?
     - in this case, STOP, brief user before moving onto 2.

2. Perform a systematic review if the same root cause affects elsewhere in the codebase
   - Search for the same underlying pattern, not just the same error string
   - Create an issue on the detected forge for the affected repo documenting the problem
     (symptoms, root cause, reproduction steps).
   - Create additional issues on other affected repos to document
     all secondary occurrences of the same root cause

3. BEFORE writing any fix code, brief the user with:
   - The root cause (what mechanism produces the bug)
   - Which files would be changed and how
   - Whether the same root cause manifests elsewhere in the codebase
   Await user go-ahead before proceeding to step 4.

4. Fix problematic code/AGENTS.md/doc, etc. for ALL occurrences of the root cause

5. Run tests relevant to the code changes: prefer CI for the relevant scope
   (`gh workflow run ci.yml -f scope=unit`) if available. Only run locally for
   rapid iteration. (Run the full suite only if there is specific reason to
   suspect wide-ranging breakage.)
   - After tests pass, update the issue created in step 2 with the fix
     summary (what changed, which files, why).

6. Commit, push, create PR, and merge to main
