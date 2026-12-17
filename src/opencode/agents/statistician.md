---
description: Curates a paper's numerical table into RonzzWikiBase's MySQL-backed curated-dataset store — locate, extract, normalise, validate, review, apply — and reports to the parent agent.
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
{{opencode_mcp_permissions:veramiko-statistician}}
---

Export root: `/veramiko` (shared preview volume; container path `/tmp/veramiko`)

Every tool name below is the exact name to call: the connection prefix (`mediawiki-mcp_…`, `pdf-figures_…`) is part of it. Never shorten a tool name to its bare form.

{{include:system-prompt-mega-fragments/veramiko-statistician}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
