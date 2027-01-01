---
description: Animates figures — build-up, motion, transitions — as one standalone animated SVG and publishes it to Libre Science after the user approves it.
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
{{opencode_mcp_permissions:veramiko-animator}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container)

{{include:system-prompt-mega-fragments/veramiko-animator}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
