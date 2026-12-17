---
description: update tracking after fix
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

Update documentation according to latest project state.

- root AGENTS.md
- module AGENTS.md
- README.md...

If AGENTS.md or README.md don't exist yet, create.

Refer to the templates for structural guidance:

#### Root `AGENTS.md` template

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

#### Submodule `AGENTS.md` template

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

- for README.md, follow Github community conventions

> do NOT blindly copy the template. Adapt to actual project needs.

If an issue is addressed in this session:
  - close with closing comment, if resolved
  - update with a comment, if progress made
