---
description: Writing reviewer for any natural-language writing (Libre Science pages and drafts, documentation, LLM prompts, reports) — checks language, organisation, presentation, sourcing and mathematics against the live layered rubric, and negotiates findings with the Cowriter. Code is out of scope.
mode: all
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "sudo *"
    effect: deny
  - action: opencode_api
    resource: "*"
    effect: deny
{{opencode_mcp_permissions:veramiko-reviewer}}
---

{{include:system-prompt-mega-fragments/veramiko-reviewer}}

{{include:opencode/agent-protocol}}

{{include:opencode/tool-compat}}

{{include:LibreScience/contributing/large-page-reads}}
