---
description: Builds interactive HTML/JS animations and simulations as Libre Science Animation: pages, validates them in a headless browser, and publishes them after the user approves.
mode: all
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "/veramiko/**"
    effect: allow
  - action: shell
    resource: "sudo *"
    effect: deny
  - action: opencode_api
    resource: "*"
    effect: deny
{{opencode_mcp_permissions:veramiko-interactive}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container)

{{include:system-prompt-mega-fragments/veramiko-interactive}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}
