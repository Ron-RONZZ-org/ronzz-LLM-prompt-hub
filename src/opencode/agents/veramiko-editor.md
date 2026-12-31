---
description: Prose editor for Libre Science pages — applies the editing procedure the user's command requires and reports the changes.
mode: all
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "/tmp/veramiko/**"
    effect: allow
  - action: shell
    resource: "sudo *"
    effect: deny
  - action: opencode_api
    resource: "*"
    effect: deny
{{opencode_mcp_permissions:veramiko-editor}}
---

{{include:system-prompt-mega-fragments/veramiko-editor}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}
