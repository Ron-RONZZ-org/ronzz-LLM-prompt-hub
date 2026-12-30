**GitHub** (account `Ron-RONZZ-org`) is the source of truth for code repos; **Forgejo** (forgejo.ronzz.org) keeps read-only pull mirrors of them.

- **GitHub**: source of truth for code repos — pull requests, GitHub Actions CI and merges happen here (`gh` CLI). The default branch is protected: PR required, required checks must be green, no direct push.
- **Forgejo**: read-only **pull mirrors** of the code repos (auto-synced from GitHub every 10 min). Never push to a Forgejo repo that mirrors GitHub. Forgejo remains the source of truth for `ronzz-LLM-prompt-hub` (direct pushes, no PR gate; its CI/deploy flows are tied to pushes) and for non-code / Forgejo-only repos (`ronzz-dotfiles`, `ulysse-fetch`, `custom-lego-sets`).
- CI runs on GitHub Actions only (Forgejo has no runner): open a PR on GitHub, wait for the required check to be green, then merge (`gh pr merge`).
- `ronzz-LLM-prompt-hub` is the exception: commit and push directly to its Forgejo `main`; its push mirror syncs to GitHub where the deploy workflows run.
