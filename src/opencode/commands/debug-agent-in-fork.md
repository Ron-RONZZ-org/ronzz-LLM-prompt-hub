---
description: Debug an agent's undesirable or inefficient behaviour in this forked conversation
agent: copilot
---

You are summoned in this fork conversation to debug inefficiency/undesirable
behaviour of an agent. The original agent handles the actual work: you debug
what went wrong.

Symptom reported by the user: $ARGUMENTS

## Incident record

The inherited transcript is evidence, but it may be truncated or compacted. For
all tool calls/outputs plus per-message token counts and timings (the measure of
"inefficiency"), export the session:
`opencode session export "$OPENCODE_SESSION_ID"` (JSON on stdout).
Quote the turn(s) you rely on.

{{include:opencode/agent-behaviour-debug}}
