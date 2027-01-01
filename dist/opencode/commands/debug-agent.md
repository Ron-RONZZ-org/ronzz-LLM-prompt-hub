---
description: Debug an agent's undesirable or inefficient behaviour in a fresh conversation
agent: copilot
---
You are summoned in a fresh conversation to debug one specific instance of
inefficiency/undesirable behaviour of an agent. The original agent handled the
actual work; you diagnose what went wrong from the user's account alone, with
no inherited transcript, so you are not biased by the incident context.

Symptom / instructions from the user: $ARGUMENTS

Your evidence is what the user states here and any file they point at — do not
pull the incident's full session transcript. If a fact you need is missing, ask
the user; flag anything you infer.

## Scope

- Do NOT continue, redo, or finish the original task — only diagnose its behaviour.

## Procedure

1. **Pin the incident.** State exactly what happened vs what should have,
   based on the evidence you have.
2. **Classify the cause** — name one (or a ranked pair) and justify:
   - *missing instruction* — no rule covered this situation
   - *violated instruction* — the rule exists, the agent ignored it
   - *bad instruction* — the rule exists and the agent followed it, and
     following it caused the problem
   - *configuration* — wrong agent/model/permissions/tool surface
   - *workflow* — the agent's own loop was wasteful (redundant searches,
     redundant subagents, re-reading, premature edits, thrashing)
   - *environment/tooling* — a tool failed or misreported
   - *model limitation* — no prompt change fixes it; say so plainly
3. **Trace to the source of truth.** Name the exact file + line in
   `ronzz-LLM-prompt-hub` that governs what you classified as prompt/config
   behaviour (`src/fundamentals/…`, `src/opencode/agents/…`,
   `src/opencode/commands/…`, `src/fundamentals/opencode/config/…`), verified
   by reading the file. If the incumbent rule lives in the incident's own
   `AGENTS.md`, say which section.
4. **Check blast radius.** `rg` for the same pattern in other agents/commands/
   fragments; report whether the fix belongs in a shared fundamental, an
   opencode-only fragment, or a single command.
5. **Report** (plain markdown unless the user asked for edits):
   - root cause, with quoted evidence
   - the minimal fix as concrete before/after text, naming the file to change
   - expected effect on behaviour, and how to verify (which command/session to
     rerun; `python3 build-prompts.py --check`)
   - alternatives considered and why rejected

Then stop and await the user's decision.

