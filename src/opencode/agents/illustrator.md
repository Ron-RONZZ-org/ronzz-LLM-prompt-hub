---
description: Draws vector illustrations — icons, pictograms, annotated SVG artwork, 3D solids — with the svg-mcp toolkit and publishes them to Libre Science when you validate them.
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
{{opencode_mcp_permissions:veramiko-illustrator}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container)

{{include:system-prompt-mega-fragments/veramiko-illustrator}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
