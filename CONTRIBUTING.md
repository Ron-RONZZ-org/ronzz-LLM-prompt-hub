# Contributing to the ronzz.ORG prompt library

Technical guide for adding, editing, building, and publishing prompts.

Just want to *use* the prompts? See **[USERGUIDE.md](USERGUIDE.md)** instead.

## Repository layout

| Path | Content |
| --- | --- |
| `src/fundamentals/` | Shared behaviour fragments + org policy (`org-context.md`, `credential-policy.md`, `forge-posture.md`, …). Define each rule here, once. Not standalone prompts. |
| `src/fundamentals/coding/` | Software-development snippets (git, worktree, forge ops, testing, …) — reusable by any LLM code client, not just opencode. |
| `src/fundamentals/system-prompt-mega-fragments/` | Shared body of the Veramiko / Cowriter / Reviewer / Editor model prompts. Both `src/system-prompt/veramiko-*.md` (Open WebUI) and `src/opencode/agents/<model>.md` include the same mega fragment; each wrapper adds only its frontmatter, connection-prefix statement, export root (`/exports` vs `/veramiko`), and client-only includes. |
| `src/fundamentals/opencode/` | Opencode-only behaviour fragments: agent protocol, file access, tool-name compatibility, and the Veramiko preview workflow (`send_to_user`, `/tmp/veramiko`). `config/` holds the shared JSONC fragments (`plugins`, `mcp`, `provider`, `experimental`, `defaults`, permission rules) that compose `opencode-client.jsonc` and `opencode-server.jsonc` via `{{include_jsonc:...}}`. |
| `src/<scenario>-prompts/` | Scenario prompts (`Help-Contributing.md`, system prompts, …). The files people actually work with. |
| `src/system-prompt/` | **System prompts** for Open WebUI custom Models. Each file's YAML frontmatter declares the model (`name`, `description`, `tags`, `base_model`, `builtin_tools`, `tool_ids`, optionally `access_groups`, plus the opencode-only `opencode_additional_tools` / `opencode_tool_filter` overrides); the body is the system prompt. |
| `src/opencode/` | **Sources for the opencode agent config**: `AGENTS.md`, `agents/` (primary + subagents, including the Veramiko / Cowriter wrappers), `commands/` (hand-written commands; prompt sources also generate commands at build time), `opencode-client.jsonc` and `opencode-server.jsonc`, plugins (including `veramiko-preview` for `send_to_user` and the shared preview server), proxy, `docs/`, and the `AGENTS-gh-cli.md` reference. Built (with the same `{{include:}}` mechanism plus `{{include_jsonc:...}}` for the JSONC configs) into `dist/opencode/`. |
| `src/fundamentals/templates/` | Reusable AGENTS.md templates included by the `AGENTSmd-init`, `docs`, and `init` commands. |

Opencode Veramiko agent permissions are generated at build time from the matching Open WebUI system prompt (`src/system-prompt/veramiko-<model>.md`): a `{{opencode_mcp_permissions:veramiko-<model>}}` line in the agent frontmatter expands to deny `<server>_*` wildcards plus allow rules for the model's `tool_ids` + `tool_filter`. Change `tool_filter` in the system prompt, rebuild, and never hand-edit the generated permission list.

For a model whose Open WebUI and opencode tool surfaces differ, add the optional flat frontmatter keys (ignored by `sync-owui.py`):
- `opencode_additional_tools: [server:mcp:uml-mcp]` — extra opencode MCP servers appended to the `tool_ids` that resolve against the shared MCP config (`src/fundamentals/opencode/config/mcp.jsonc`). An Open WebUI `tool_ids` entry whose server is not configured there is dropped for opencode (the build prints a one-line notice); an entry in `opencode_additional_tools` that is not configured fails the build.
- `opencode_tool_filter: [...]` — replaces `tool_filter` for the generated opencode permissions.
The build fails if neither `tool_filter` nor `opencode_tool_filter` is present. The prompt's connection-prefix statement lives in each wrapper (Open WebUI vs opencode prefixes can differ), not in the shared mega fragment.
| `dist/` | **Generated** flat prompts (`*.prompt.md`) **and** the generated opencode config tree (`opencode/`). Never hand-edit — rebuilt with `build-prompts.py`. |
| `build-prompts.py` | The build script (pure stdlib Python, no dependencies). |
| `lefthook.yml` | Pre-commit hook: rebuilds `dist/` and stages it with the commit. |
| `sync-owui.py` | Pushes `dist/` to Open WebUI — see [Publishing](#publishing-open-webui) below. |
| `AGENTS.md` | Repo conventions for agents/contributors. |

`src/fundamentals/` is **not** published on its own: fragments exist only to be
pulled into prompt files with `{{include:}}`.

## Writing prompts

### Shared snippets and `{{include:}}`

All fundamental style directives (e.g. "do not guess") live as `md` snippets in
`src/fundamentals/`. Include them in any prompt file:

```markdown
{{include:do-not-guess}}        # expands into src/fundamentals/do-not-guess.md in dist/ on compile
{{include:wikibase/wikirules}}  # expands into src/fundamentals/wikibase/wikirules.md in dist/ on compile
```

- Include paths are relative to `src/fundamentals/`; the `.md` extension is added
  automatically.
- Nested includes are allowed (`style.md` may itself include `do-not-guess.md`).
- Directives inside fenced code blocks are **not** expanded.
- To show a *literal* `{{include:…}}` in a prompt (meta-prompts!), write
  `{{!include:…}}` — the `!` escapes it.
- **Never copy-paste a rule out of `src/fundamentals/` into a scenario file.**
  Include it, so the rule has a single source of truth instead of a million orphaned duplicates.

### Tool references and `{{tool:…}}`

Never write a raw MCP tool name in prompt prose (neither `mediawiki-mcp_get-page-content`
nor `tools["mediawiki-mcp"]["get-page-content"]`). Use a client-neutral placeholder:

```markdown
{{tool:<server>:<raw-tool-name>}}
```

`<server>` is the MCP server key from `src/fundamentals/opencode/config/mcp.jsonc`
(e.g. `mediawiki-mcp`, `svg-mcp`, `paper-search-scihub`); `<raw-tool-name>` is
the MCP tool's raw name (e.g. `add_rect`, `get-page-content`). The build expands the
placeholder per target:

| Target | Expansion |
| --- | --- |
| Open WebUI prompts (`dist/system-prompt/*.prompt.md`, other prompt trees) | `<server>_<tool>` (e.g. `svg-mcp_add_rect`) |
| opencode agents / commands / AGENTS.md (`dist/opencode/`) | `tools["<server>"]["<tool>"]` — the Code Mode path called inside the `execute` tool |

- Placeholders are expanded in prose **and** fenced code blocks, after include
  expansion; YAML frontmatter is left verbatim (`tool_filter` keeps bare tool
  names).
- An unknown server or a malformed `{{tool:…}}` fails the build.
- All MCP servers use Code Mode (the opencode default); `codemode: false` is
  not set. `src/fundamentals/opencode/tool-compat.md` explains the Code Mode
  calling convention to opencode agents.

### System prompts → Open WebUI Models

A file under `src/system-prompt/` becomes a custom **Model** on
`llm.ronzz.org`. Its YAML frontmatter must be a **flat subset** —
`key: value` or `key: [a, b]`, nothing nested — because `sync-owui.py` parses it
with a minimal reader, not a full YAML engine:

```yaml
---
name: Veramiko Science
description: Scientific research assistant — literature review, analysis, drafting, and citation.
tags: [Science, Research]
base_model: deepseek-flash
builtin_tools: [time, user_input, memory, knowledge, files, web_search, code_interpreter, skills]
tool_ids: [server:mcp:mediawiki-mcp]
---
```

Optional flat keys for guardrailed models:

| Key | Effect |
|---|---|
| `filter_ids: [legal-cite-guard]` | Writes `meta.filterIds` (Open WebUI outlet/inlet filters). |
| `capabilities_off: [web_search]` | Starts from the default capability set and turns the named ones off. |
| `default_feature_ids: []` | Overrides the default composer features (the default is code interpreter + web search). |
| `max_tokens: 8192` | Writes `params.max_tokens`. |

Without these, adopting an unmanaged model would drop its filter, re-enable
web search and reset its token cap. The legal jurists use all four.

#### opencode-only models (`owui_compatible: false`)

A model can stay in `src/system-prompt/` and be **opencode-only**: the file
keeps the familiar place and its frontmatter keeps the metadata the build
needs, but the sync never publishes it to Open WebUI.

```yaml
---
name: Veramiko Lego Builder
owui_compatible: false
tool_ids: [server:mcp:brickcad, server:mcp:mediawiki-mcp]
tool_filter: [parts_search, part_info, …]
opencode_tool_filter: ["brickcad:*", "mediawiki-mcp:get-page-content", …]
---
```

- `owui_compatible: false` — `sync-owui.py` skips the model (and prunes it if
  it was published before); the public prompt store does not list it as a
  Veramiko model. The opencode agent still takes its permissions from the
  same frontmatter.
- `opencode_tool_filter` — the opencode-only permission list. A bare entry
  applies to every server of the model (`server_tool`); a scoped entry
  `server:tool` applies to that server only, and `server:*` allows every tool
  of that server. Use it to open one server completely (`"brickcad:*"`) while
  keeping the wiki locked to the tools the model really needs.

Built-in tools are declared per model with `builtin_tools` (an **allow-list**
over the categories in the model editor's *Builtin Tools* panel). When the key
is present, a category is enabled only if it is listed, and every other known
category is written off; when it is absent, Open WebUI's default applies (all
on). An unknown name fails the sync. The recognised names are `time`,
`user_input`, `memory`, `chats`, `notes`, `knowledge`, `files`, `channels`,
`notifications`, `web_search`, `image_generation`, `code_interpreter`, `tasks`,
`automations`, `calendar`, `subagents`, `skills`. `subagents` is the per-model
permission to call `delegate_task` (a parent can delegate); it is **not** the
same as the `subagent` tag, which makes a model a delegation *target*.

| Key | Effect |
| --- | --- |
| `name` | Display name of the model in Open WebUI. |
| `description` | Model description shown in the model picker. |
| `tags` | List; shown as model tags. Include `subagent` to make the model a visible-session delegation target (`delegate_task`). |
| `base_model` | Underlying model (default `deepseek-flash`). |
| `builtin_tools` | Allow-list of built-in tool categories (see above). |
| `tool_ids` | MCP/tool servers the model may call. |
| `access_groups` | List of Open WebUI group names. When present, only members of those groups can see the model (it replaces the default public read grant). The group must exist before the sync runs; a missing name fails the sync. |
| `profile_image_url` | Avatar (defaults to the instance favicon). |

Groups are referenced by **name**; `sync-owui.py` resolves them to ids on the
target instance at sync time, so no instance-specific ids are committed.

The rest of the file (after the frontmatter) becomes the model's system prompt.
Code interpreter and web search are switched on by default.

Every model carries the file tools: keep `files` in `builtin_tools`, do not
disable `file_upload`/`file_context` in `capabilities_off`, and include
`{{include:chat-file-tools}}` exactly once at top level in the system prompt
(never nested inside a topic fragment). `tool_filter` governs only MCP /
tool-server tools (`type` `mcp` or `external`); built-in tools such as
`list_chat_files` bypass it and are controlled solely by `builtin_tools`.
`tests/test_system_prompt_tools.py` enforces these rules on the expanded
`dist/system-prompt/*.prompt.md` files.

### Filenames become slash commands

Every other `dist/**/*.prompt.md` becomes an Open WebUI **slash-command
Prompt**, and the same prompt source also generates an opencode command at
`dist/opencode/commands/<slug>.md` (unless its frontmatter sets
`opencode_command: false`). The command is the **slugified filename stem**:
lowercased, with every run of non-alphanumeric characters collapsed to `-`.
For example, `I-will-sudo.prompt.md` → `/i-will-sudo`.

- Keep filenames descriptive and unique — two files with the same basename (in
  different folders) produce the same command, and the sync **fails loudly** on
  a collision, so rename one. Hand-written opencode commands under
  `src/opencode/commands/` collide with a generated slug only if they share the
  same stem (build fails); use `opencode_command: false` to opt a prompt source
  out.
- Optional prompt-source frontmatter controls the generated opencode command:
  `description:` (menu text), `agent:` (the opencode agent to run; when omitted
  the command inherits the currently active agent — it does not switch), and
  `opencode_command: false`. A declared `agent:` must match a file in
  `src/opencode/agents/`; an unknown name fails the build.
- Open WebUI `{{variable}}` placeholders are mapped to opencode form in the
  generated command: a single variable becomes `$ARGUMENTS`, multiple variables
  become `$1`, `$2`, … in first-occurrence order.
- The same slug rule derives the **model id** for system prompts.

### Placeholders

Prompts can carry fill-in markers such as `{{article}}` or `{{article_topic}}`. They
are passed through by `build-prompts.py` as literal text for the user/end-client to replace.

See the [official OpenWeb UI guide](https://docs.openwebui.com/features/workspace/prompts/#variables) for usage.

> `{{article topic}}` does not work. No spaces allowed in variables (upstream Open WebUI constraint).

## Building

```bash
python3 build-prompts.py            # rebuild all prompts into dist/ (never deletes)
python3 build-prompts.py --check    # exit 1 if dist/ is stale (CI / pre-commit)
python3 build-prompts.py --prune    # also delete dist/ files whose source is gone
python3 build-prompts.py --self-test  # verify the pruning policy
python3 build-prompts.py -f some-prompt.md    # rebuild only matching source files
```

After editing any source `.md` file, **rebuild** so `dist/` reflects the change.
Every generated prompt carries a header saying so; `--check` is the enforcement
tool.

A plain build **never deletes** anything: files in `dist/` with no matching
source are reported as a warning and left in place; pass `--prune` to remove
them. `dist/opencode/` is a live config directory once symlinked as
`~/.config/opencode` — `node_modules/`, `.secrets/` and package lockfiles live
there and are never treated as build output. `--self-test` asserts that
invariant (run it after touching the pruner).

### Pre-commit hook

`lefthook.yml` defines a pre-commit command that runs
`python3 build-prompts.py --prune` and then `git add -A dist`, so a source edit
cannot be committed with a stale `dist/`. It then runs
`python3 -m unittest discover -s tests -p 'test_*.py'` (including the
system-prompt tool-reference lint) and blocks the commit on failure.

Hooks are routed through the machine's global dispatcher (`~/.git-hooks`,
installed from the `ronzz-dotfiles` repository), which calls
`lefthook run --no-auto-install` for any repository that has a `lefthook.yml`.
Nothing is installed per clone on such a machine. Do **not** run
`lefthook install` there — it refuses custom hooks paths and would try to
overwrite the global dispatcher. On a machine without the dispatcher:

```bash
git clone https://forgejo.ronzz.org/ronzz-org/ronzz-dotfiles.git ~/kodo/ronzz-dotfiles
~/kodo/ronzz-dotfiles/install.sh
```

Then `git commit` rebuilds and stages `dist/` automatically. Skip it only when
the build is intentionally not run:

```bash
LEFTHOOK=0 git commit …
```

The build **auto-formats** markdown before expansion, so contributors don't have
to: trailing whitespace is stripped, blank-line runs collapse to a single blank
line, and (in prompt files) list nesting is normalized to 2-space steps while
stray indentation on plain paragraphs is dedented. Fenced code blocks,
blockquotes and YAML frontmatter are preserved; `src/opencode/` markdown keeps
its indentation byte-for-byte (frontmatter and minified lines there are
semantically meaningful).

HTML comments (`<!-- … -->`) in any source file are for contributors only — they
are stripped before expansion and never reach `dist/`.

The opencode config tree (`dist/opencode/`) is generated too, but carries **no**
generated header (agent files must start with their frontmatter, and `AGENTS.md`
feeds the model's system prompt). The files keep their exact names so they can be
symlinked directly.

### Opencode config variants (client vs server)

The opencode config is split into two generated variants that share every
section (`src/fundamentals/opencode/config/*.jsonc`, composed with
`{{include_jsonc:opencode/config/<name>}}`):

- `opencode-client.jsonc` — **strict** git permissions: destructive git
  commands ask for approval, so concurrent humans/agents on the same repository
  copy cannot overwrite each other's work. Use on workstations.
- `opencode-server.jsonc` — **intentionally loose** git permissions: local git
  operations are allowed without prompts because the agent works on
  server-side clones in a dedicated container. Force pushes to shared remotes
  still ask in both variants. Risk: an agent can overwrite your own work if you
  both edit the same repository copy.

opencode's config discovery only reads `opencode.json` / `opencode.jsonc` from
the config directory, so each machine selects its variant with a gitignored
symlink inside the live config dir (created once per clone):

```bash
# workstation
ln -sfn opencode-client.jsonc ~/repo/ronzz-LLM-prompt-hub/dist/opencode/opencode.jsonc
# server container
ln -sfn opencode-server.jsonc /opt/opencode/home/rongzhou/repo/ronzz-LLM-prompt-hub/dist/opencode/opencode.jsonc
```

## Publishing

### Open WebUI (`llm.ronzz.org`) {#publishing-open-webui}

`sync-owui.py` pushes `dist/` to the ronzz.ORG Open WebUI instance ("Veramiko",
`llm.ronzz.org`). The mapping is by location under `dist/`:

| Source | Open WebUI |
| --- | --- |
| `dist/system-prompt/*.prompt.md` (i.e. `src/system-prompt/`) | a custom **Model** (frontmatter sets metadata; body is the system prompt) |
| every other `dist/**/*.prompt.md` | a **Prompt** — the `/slash` command inserted into the chat composer |

```bash
OWUI_API_KEY=sk-… python3 sync-owui.py --dry-run   # preview the changes
OWUI_API_KEY=sk-… python3 sync-owui.py             # rebuild dist/ and apply

# the admin key is kept locally and gitignored:
OWUI_API_KEY=$(cat .secrets/owui-api-key) python3 sync-owui.py --dry-run
```

Deployment reference: [RonzzIT:Deployment/OpenWebUI → Prompt hub sync](https://librescience.org/wiki/RonzzIT:Deployment/OpenWebUI#Prompt_hub_sync_(ronzz-LLM-prompt-hub)).

Every item the sync writes is tagged `meta.managed_by = "ronzz-LLM-prompt-hub"`.
Managed items are updated in place, and **hard-deleted** when their source is
removed — so **delete a prompt by deleting its source file**. Hand-made items
are never deleted; an item whose id/command collides with a repo item is
*adopted* (updated and tagged), never duplicated. `--no-prune` (add/update only)
and `--no-build` are also available.

**Do not create prompts or models by hand in the Admin UI** — the sync only
manages what it published, so a hand-made item is never updated or removed.

`OWUI_API_KEY` is an **admin** API key — enable it once at *Admin → Settings →
Authentication → Enable API Keys*, then copy the key from *Account → API Keys*.
It is a secret: never commit it (see `src/fundamentals/credential-policy.md`).

#### CI constraints — `.github/workflows/ci.yml` and `sync-owui.yml`

`github.com/Ron-RONZZ-org/ronzz-LLM-prompt-hub` is the source of truth
(`forgejo.ronzz.org` is a read-only pull mirror). The PR gate
`.github/workflows/ci.yml` (required check `test`) runs
`python3 build-prompts.py --check` and the unit test suite. On every push to
`main` (i.e. a merged PR) `.github/workflows/sync-owui.yml`:

1. warns (non-fatally) if the committed `dist/` is stale,
2. **rebuilds `dist/` from `src/`** — a commit that forgot to run
   `build-prompts.py` still publishes the right content,
3. runs the sync against `llm.ronzz.org` using the repository secret
   `OWUI_API_KEY`.

Merging to `main` therefore updates the instance within ~2 minutes. What this
means when you write a prompt:

- **Frontmatter must stay flat** — the sync parses it with a minimal reader, so
  nested YAML breaks the run.
- **Command/model ids are derived from filenames** and must be unique across the
  whole `dist/` prompt tree.
- The **committed `dist/`** still matters: `dist/opencode/` consumers symlink it,
  so run the build and commit the result even though CI rebuilds anyway.

### Prompt store website (GitHub Pages)

`dist/` is also rendered into a browsable, searchable **prompt store** and
published to GitHub Pages:
<https://prompts.ronzz.org/>.

- **Generator** — `site/` is an [Astro](https://astro.build) project.
  `site/scripts/prepare-content.mjs` reads `dist/**/*.prompt.md` (plus
  `USERGUIDE.md` and `CONTRIBUTING.md`), strips the generated header and YAML
  frontmatter — the same normalisation `sync-owui.py` applies — and emits
  `site/src/data/*.json` plus a client-side `search-index.json`. Astro then
  renders the home page (title, search box, tiles), `/userguide`,
  `/contributing`, `/themes` (a tree of every prompt), and one page per prompt
  (`/prompts/<path>`) with the prompt shown in a bordered box, a
  **Rendered/Source** toggle, and a **Copy** button that yields exactly the text
  Open WebUI receives. A search box also sits in the site header on every page
  (the home page keeps its larger hero search), and `/themes` adds an inline
  filter box.
- **Deployment** — `.github/workflows/pages.yml` rebuilds `dist/`, runs
  `npm ci && npm run build` inside `site/`, and deploys `_site/` with
  `actions/deploy-pages`. The repository must have Pages set to build from
  **GitHub Actions** (Settings → Pages → Source).
- **Local preview** — requires Node 24.18.0 (pinned in `.nvmrc`; npm refuses
  other versions via `engine-strict`):
  ```bash
  nvm use                               # reads .nvmrc
  cd site && npm ci && npm run build    # writes ../_site
  cd site && npm run dev                # dev server, live reload
  ```
- **Domain** — served at <https://prompts.ronzz.org>. `site` and `base` are set
  in `site/astro.config.mjs`, the domain is declared in `site/public/CNAME`, and
  the same domain must be set in the repo's Pages settings. DNS is a Cloudflare
  `CNAME` for `prompts` → `ron-ronzz-org.github.io` (grey cloud, so GitHub can
  issue its own TLS certificate) — see `RonzzIT:Runbook/Cloudflare`.

## Contributor conventions

- NEVER edit `dist/`; edit the source, then rebuild.
- NEVER copy-paste a rule from `src/fundamentals/` into a scenario file —
  `{{include:}}` it.
- Keep `src/fundamentals/` entries generic; no scenario-specific claims.
- Don't put credentials in prompts — reference their storage location instead.
- When changing the opencode tree (`src/opencode/`), rebuild and verify:
  `python3 build-prompts.py --check`.
- Run `python3 build-prompts.py --check` before you commit.

## Checklist — adding a new prompt

1. Create `src/<scenario>-prompts/<Descriptive-Name>.md` (a unique filename
   becomes a unique slash command).
2. Reuse shared rules with `{{include:…}}` instead of copying them.
3. For a system prompt, put it under `src/system-prompt/` with flat frontmatter.
4. Run `python3 build-prompts.py` and commit the rebuilt `dist/`.
5. Verify: `python3 build-prompts.py --check`.
6. Open a PR against GitHub `main`; once the required `test` check is green,
   merge it — the post-merge CI publishes it to Open WebUI and the prompt store.
