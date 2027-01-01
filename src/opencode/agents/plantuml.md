---
description: Turns a request into a PlantUML (or GraphViz/Mscgen/Mermaid) diagram, validates it, and writes it into a Libre Science page as a native tag.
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
{{opencode_mcp_permissions:veramiko-plantuml}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container)

{{include:system-prompt-mega-fragments/veramiko-plantuml}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
