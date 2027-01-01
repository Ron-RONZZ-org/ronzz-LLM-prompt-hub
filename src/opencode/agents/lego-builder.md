---
description: Designs LEGO models with brickcad (LDraw CAD): places real catalogue parts by their connectors, checks collisions, stability and build order, renders the model, and writes the instruction manual, the parts list and the BrickLink wanted list.
mode: all
permissions:
  - action: edit
    resource: "*"
    effect: deny
  # The model package lives in the project directory. Both forms are listed:
  # {env:HOME} is machine-independent, the absolute path is the server's.
  - action: edit
    resource: "{env:HOME}/repo/lego-set/*"
    effect: allow
  - action: edit
    resource: "/home/rongzhou/repo/lego-set/*"
    effect: allow
  - action: shell
    resource: "sudo *"
    effect: deny
  - action: opencode_api
    resource: "*"
    effect: deny
{{opencode_mcp_permissions:veramiko-lego-builder}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container) — the model package itself lives in the project directory `~/repo/lego-set`.

{{include:system-prompt-mega-fragments/veramiko-lego-builder}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
