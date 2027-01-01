# ronzz-LLM-prompt-hub — repo conventions

This repo is the shared prompt hub for ronzz.ORG. It holds two kinds of content:

- **Prompt sources** (`src/<scenario>-prompts/`, `src/system-prompt/`, `src/oneliners/`, …) — expanded by `build-prompts.py` into flat, copy-paste-ready prompts in `dist/*.prompt.md`.
- **The opencode config tree** (`src/opencode/`) — expanded into `dist/opencode/`, which users symlink as `~/.config/opencode`. `dist/opencode/AGENTS.md` is the org-wide system instruction for coding agents.
- **Open WebUI models** (`src/system-prompt/`) — each file becomes a custom Model on `llm.ronzz.org`; its YAML frontmatter declares the model, the body is the system prompt. Pushed by `sync-owui.py` (see `CONTRIBUTING.md`).
- **Shared model prompts** (`src/fundamentals/system-prompt-mega-fragments/`) — the shared body of a model prompt; the Open WebUI wrapper (`src/system-prompt/`) and the opencode agent (`src/opencode/agents/`) each add their own frontmatter/export root/connection-prefix statement/client-only includes around the same mega fragment.
- **Opencode-only fragments** (`src/fundamentals/opencode/`) — agent protocol, file access, tool compatibility, forge detection, delegation, image staging, and Veramiko preview workflow (used only by `src/opencode/agents/` and commands). The shared opencode config sections live in `src/fundamentals/opencode/config/*.jsonc` and compose `src/opencode/opencode-client.jsonc` (strict git permissions) and `src/opencode/opencode-server.jsonc` (loose git permissions) via `{{include_jsonc:...}}`; each machine selects one with a gitignored `dist/opencode/opencode.jsonc` symlink.
- **Prompt store website** (`site/`) — an Astro site that renders `dist/` into a searchable browsable store, deployed to GitHub Pages by `.github/workflows/pages.yml`. Docs in `CONTRIBUTING.md`; end users should read `USERGUIDE.md`.

## Working in this repo

- **Organization context & policy**: `src/fundamentals/org-context.md`, `src/fundamentals/credential-policy.md`, `src/fundamentals/forge-posture.md` — extend these, never duplicate their content into a prompt.
- **Software-dev conventions**: `src/fundamentals/coding/` (git, worktree, forge ops, testing, …) — shared by any LLM code client; keep them client-agnostic.
- **Libre Science conventions**: `src/fundamentals/LibreScience/`, grouped by theme — `semantics/` (entity model, statement rules, page quoting), `samples/`, `writing/` (style), `math/`, `drawing/`, `contributing/`, `editorial/` (live rule pointer), `review/` (criteria, checks, protocol, gate). This is instance-specific: wiki-agnostic writing craft stays in `src/fundamentals/writing/`.
- **Live wiki style rules (single source of truth)**: the editorial rules live on the wiki as `Help:Contributing/styleGuide` (editorial guide + house conventions) and `Help:Contributing/styleGuide/reviewRubric` (numbered, scoreable criteria; transcludes the sourcing/maths guidance via `#lst` section transclusion). The canonical live-fetch pointer is `src/fundamentals/LibreScience/editorial/live-rules.md` (the two LLM-context URLs, `?action=raw&templates=expand`); the pointer fragments `src/fundamentals/wikitext/wikitext-conventions.md`, `src/fundamentals/LibreScience/writing/librescience-style-convention.md`, and `src/fundamentals/LibreScience/writing/writing-style-guide.md` include it — never copy rule text into them. Edit the wiki pages to change a rule. The Cowriter, Veramiko Reviewer, Veramiko Editor, and review commands fetch the same pages with `llm-context-get`; there is no `prose-contract.md` any more.
- **Include a graphic**: the editorial rule lives in the live review rubric/style guide (Organisation section, criterion O7); the full priority ladder and upload procedure live on the wiki at `Help:Contributing/LLMGuide/Media` (fetched on demand with `llm-context-get`). The legacy fragment `src/fundamentals/LibreScience/drawing/include-graphics.md` is not included by default. Mirror changes onto `Help:Contributing/LLMGuide/Media`.
- **NEVER edit `dist/`** — edit the source under `src/`, then rebuild: `python3 build-prompts.py`.
- After any change, run `python3 build-prompts.py --check` to confirm `dist/` is consistent.
- **Pre-commit hook** — `lefthook.yml` rebuilds (`--prune`) and stages `dist/` with every commit. Hooks run through the machine's global dispatcher (`~/.git-hooks`, from the `ronzz-dotfiles` repo), which calls `lefthook run --no-auto-install`; do **not** run `lefthook install` on such a machine. On a machine without the dispatcher, install it once per clone (see `CONTRIBUTING.md`).
- **NEVER edit generated site output** — `_site/`, `site/src/data/`, `site/public/search-index.json` are build artifacts; the source is `dist/` + the root markdown docs + `site/src/`.
- Follow the conventions in `CONTRIBUTING.md` (contributor conventions section).
- **GitHub is the source of truth**: open a PR against `main` and merge on green CI (Forgejo is a read-only pull mirror — never push there)

See `https://librescience.org/wiki/RonzzIT:Main` for ronzz.ORG IT docs.
