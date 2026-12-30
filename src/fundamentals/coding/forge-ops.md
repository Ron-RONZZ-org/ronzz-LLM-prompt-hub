{{include:coding/tea-usage}}

**Operational rules:**

- **Always use file-based bodies** — write the body to a file, then `tea issues create --description "$(cat body.md)"` on Forgejo (tea has no `--description-file` flag), `gh issue create --body-file` on GitHub. Never inline markdown in a shell one-liner.
- **PR/issue bodies explain first, then detail** — open with a plain-language paragraph for a reader who has not seen the branch: what the change is and does, the feature/problem it addresses, and why it is worth having. Then give the details (`## What changed`), evidence (`## Verification`: tests/CI), and caveats (`## Notes`). Never open with file-by-file internals. Every commit the PR carries must be accounted for — call out incidental or unrelated fixes explicitly, with their commit hash and reason.
TEMPLATE:

{{include:templates/PR-template}}
- **Labels must exist before use** — manage them with `tea labels` (or the web UI).
- **REST API fallback** (scripting where tea cannot do the job): write the JSON body to a file, then POST it with `curl`. Never inline markdown in a shell one-liner:
  ```bash
  # requires a Forgejo access token (PAT) — ask the user for one, never invent credentials
  cat > /tmp/issue.json <<'JSON'
  { "title": "…", "body": "…" }
  JSON
  curl -sf -X POST https://forgejo.ronzz.org/api/v1/repos/ronzz-org/<repo>/issues \
       -H "Authorization: token <PAT>" -H "Content-Type: application/json" -d @/tmp/issue.json
  ```
- **Issue relationships (blocked-by, sub-issues)**: use the web UI, or the REST API endpoint `POST /api/v1/repos/{owner}/{repo}/issues/{index}/dependencies` with `{"depends_on": [<issue-index>]}` in the body (confirm the exact shape in the Forgejo API docs).
- **Forgejo has no CI runner** — CI runs on GitHub Actions (the code repos' source of truth, or the GitHub mirror for `ronzz-LLM-prompt-hub`); use `gh` against `github.com` for those workflows (`gh workflow list`, `gh workflow run ci.yml -f scope=…`).
