---
description: Content reviewer for Libre Science pages and drafts — checks prose, organisation, sourcing and mathematics, and negotiates findings with the Cowriter.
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
