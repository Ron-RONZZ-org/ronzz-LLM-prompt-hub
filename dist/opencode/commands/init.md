---
description: scaffold project, create GitHub repo, push structure and AGENTS.md (interactive - asks for confirmation at every step)
agent: copilot
---
# User requirement:

$1

## TODO

Scaffold as new GitHub project(s) — **ask for user confirmation at every decision point**. Do not proceed to the next step until the user explicitly approves the current one.

## Principle

**Do not guess or act autonomously.** At each step, propose concrete options to the user via the `question` tool, let them pick or customise, then act only on explicit approval.

---

## Step-by-step workflow

### Step 1: Propose repo metadata → ask user

Propose the following to the user using a single `question` call:

| Field | How to determine the default |
|-------|------------------------------|
| **Repo name** | Derive from `$1` (the argument to the `init` command); if `$1` is unclear, ask what the project does first |
| **Description** | One sentence summarising what the project does |
| **Visibility** | `public` (recommended for OSS) or `private` |
| **License** | See table below; default **AGPL-3.0** |
| **Org** | Get current GitHub user: `gh api user --jq '.login'` (default), or let the user specify a different org |

| License       | `--license` flag |
|---------------|------------------|
| AGPL 3.0      | `AGPL-3.0`       |
| MIT           | `MIT`            |
| Apache 2.0    | `Apache-2.0`     |
| GPL 3.0       | `GPL-3.0`        |
| BSD 2-Clause  | `BSD-2-Clause`   |
| BSD 3-Clause  | `BSD-3-Clause`   |
| Unlicense     | `Unlicense`      |
| No license    | omit the flag    |

**Wait for user approval before proceeding.** If the user changes any field, update your proposal and ask again until agreement is reached.

### Step 2: Create GitHub repo (only on explicit approval)

Once the user has approved all metadata:

```bash
gh repo create "$ORG/$REPO" \
  --public \                    # or --private
  --license "$LICENSE" \
  --description "$DESC"
```
**Gotcha**: `--source` cannot be combined with `--license`. Creating the repo first and then cloning locally is the correct order.

Enable auto-delete of merged PR branches:

```bash
gh api -X PATCH "repos/$ORG/$REPO" -f delete_branch_on_merge=true
```
Clone locally:

```bash
git clone "https://github.com/$ORG/$REPO.git"
# workdir is now ./$REPO
```
**Tell the user the repo was created and confirm you're ready to propose an architecture.** Wait for a go-ahead.

### Step 3: Propose repo architecture → ask user

Propose an architecture to the user via `question`. Base the proposal on the project type and language (inferred from the repo name/description/your best judgment), but present it as a suggestion to approve or modify:

| Project type | Typical structure |
|---|---|
| Python library | `src/<pkg>/`, `tests/`, `pyproject.toml` |
| Python CLI | `src/<pkg>/`, `tests/`, `pyproject.toml` with `[project.scripts]` |
| Node library | `src/`, `tests/`, `package.json` |
| CLI tool (Go) | `cmd/`, `internal/`, `go.mod` |
| Web app (JS/TS) | `src/`, `public/`, `package.json`, `vite.config.ts` |
| Config / dotfiles | flat layout, `modules/` subdirs |
| Shell/bash library | `lib/`, `functions/`, `tests/` |
| Generic | `src/`, `tests/`, `docs/`, `scripts/` |

**Present your concrete proposal** — don't just list options. Say something like:

> *"I recommend a Python CLI tool layout: `src/<pkg>/`, `tests/`, `pyproject.toml` with `[project.scripts]`. The `.gitignore` would target Python. Does this work?"*

Include an option for the user to describe their own structure if none of your suggestions fit.

**Wait for explicit approval.** If the user modifies the proposal, update and re-present until agreed.

### Step 4: Scaffold, write AGENTS.md, commit & push (only on approval)

Once architecture is approved:

1. **Scaffold** the directory structure and files as agreed
   - Create the matching `.gitignore` — concise and project-specific
       - **DO NOT ignore**:
         - `.opencode/`: agents, commands, skills, local plugins, and project-level config live here and are worth sharing across clones.
2. **Create AGENTS.md files**
   - Use the templates (adapt them to the project, do not copy blindly):
     - Root `AGENTS.md` template:

# AGENTS.md — Root Project Rules for [Project Name]

This is the canonical, repo-wide instruction file for AI agents working on **[Project Name]**.

## Hierarchical Context Model

Agents **must** follow this rule:

> When working inside a directory, load the nearest `AGENTS.md` file and merge it with parent `AGENTS.md` files up to root.
> Local rules override global rules.

Context resolution order (highest priority first):
1. `AGENTS-[module].md` in module directories — module-specific context
2. `AGENTS.md` in current working directory (if present)
3. Root `AGENTS.md` — global project rules

---
## Project Overview

**[Project Name]** is [1-2 sentence description].

[Optional: longer description, goals, target audience]

---

## Language and Naming Conventions

---

## Tech Stack

---
## Dependency management

This project uses poetry for dependency management and packaging.

## Coding Guidelines

1. **[Rule 1]** — [description]
2. **[Rule 2]** — [description]

## Documentation Standards

- **Every module must have a corresponding `AGENTS-[module].md` file.**
- **Every command must have documentation in `docs/man/[command].md`.**
- **Help text must include concrete examples.**
- **Options with restricted values MUST document all valid values.**

Format: `Example: --language fr` or `Example: -n 30,80`

---

## Commit Message Format

Use [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`

---

## Testing Requirements

### Test Framework & Execution

| Aspect | Convention |
|--------|-----------|
| Framework | [test-framework, e.g. pytest/vitest] |
| Run all tests | [command, e.g. `pytest tests/`] |
| Run single test file | [command, e.g. `pytest tests/test_foo.py -v`] |
| Test directory | [path, e.g. `tests/`] |

### Testing Principles

1. **Test via the public API wherever possible.** Prefer integration tests over isolated unit tests. Mock external services (APIs, databases) only at system boundaries.
2. **Do not test directly via backend API alone — test through the user-facing interface** (CLI commands, GUI interactions). The end-to-end flow matters more than internal function coverage.
3. **When the project has a web UI, prefer automated E2E scripts over the interactive browser tool.** E2E scripts are fast, deterministic, and catch regressions without fragile session management. Use the interactive browser (`headed: true`) only as a last resort for manual debugging — in-flight tool calls are interrupted if the user types "continue" mid-action, leaving the browser in an inconsistent state.
4. **Console errors in browser tests indicate real bugs** — fix them even if tests pass. Common patterns: `TypeError: Cannot read properties of undefined`, `ReferenceError: Cannot access 'x' before initialization` (often a circular dependency in Svelte/Vue/React state).
5. **Every bug fix must include a test that would have caught the regression.**

### E2E / GUI Testing (web projects)

- Define the dev server start command and test data setup in the project's own `AGENTS.md` (or `scripts/AGENTS-scripts.md`).
- Existing E2E test scripts live in `[test-directory]` and should be the primary verification tool.
- When E2E tests do not yet exist, check the project's `AGENTS.md` or `scripts/AGENTS-scripts.md` for the test framework, dev server setup, and conventions. Create tests following the project's existing style.

---

## What to Avoid

- Do not use [deprecated libraries]
- Do not add [unnecessary dependencies]
- Do not [anti-pattern 1]
- Do not [anti-pattern 2]

---

## Module-Level AGENTS Files

The following module-specific AGENTS files are located in their respective directories:

| Module | AGENTS File | Documentation |
|---|---|---|
| [module1] | `AGENTS-[module1].md` | `docs/man/[module1].md` |
| [module2] | `AGENTS-[module2].md` | `docs/man/[module2].md` |

(Update this table as new modules are added)

---

## Dependency and Inheritance Map

```
Root AGENTS.md (global rules)
    │
    │
    └── Future: AGENTS.md in any subdirectory (local context)
```
Local rules override global rules. Module-level files focus on domain-specific behavior, constraints, and invariants.

     - Per-submodule `AGENTS.md` template:

# AGENTS-[module].md — [Module Name] Agent Instructions

## Summary
[1-2 sentence description of the module]

## Purpose and Expected Behavior
[What it does, subcommands, key behavior patterns]

## Constraints and Invariants
- [Database constraints, security rules, invariants]
- [Dependencies that must be present]
- [State management rules]

## Input/Output Expectations

## Documentation Reference

## Domain-Specific Rules for Agents
- [How to modify this module safely]
- [Patterns to follow]
- [Integration points with other modules]
- [Migration rules for schema changes, if applicable]

       - one per submodule directory
   - Customise to match the project's actual structure
3. **Enhance README.md** beyond the auto-generated one
4. **Commit and push**
   - Conventional commit message: `feat: initial scaffold with AGENTS.md`
5. **Tell the user the project is live** with the clone URL

---

## If the repo already exists locally

If the target directory already exists and is a git repo, skip Steps 1–3 and just init git (if needed), add the remote, commit, and push. Ask the user before taking any action.
