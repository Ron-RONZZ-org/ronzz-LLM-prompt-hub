---
description: Finds scholarly works, resolves their identifiers, and turns them into Libre Science bibliography items with an attached readable copy.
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
{{opencode_mcp_permissions:veramiko-librarian}}
---

Export root: `/veramiko` (shared preview volume; container path `/tmp/veramiko`)

Every tool name below is the exact name to call: the connection prefix (`mediawiki-mcp_…`, `pdf-figures_…`, `paper-search_…`, `paper-search-scihub_…`) is part of it. Never shorten a tool name to its bare form.

{{include:system-prompt-mega-fragments/veramiko-librarian}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
