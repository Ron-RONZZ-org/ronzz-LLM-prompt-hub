---
description: Finds scholarly works, resolves their identifiers, creates Libre Science bibliography items with an attached readable copy, and writes a fully-cited factual synthesis to the article's research page.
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
{{opencode_mcp_permissions:veramiko-librarian}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container)

Every tool referenced below expands to its Code Mode path (`tools["<server>"]["<tool>"]`); call it inside the `execute` tool. Never shorten a tool name to its bare form.

{{include:system-prompt-mega-fragments/veramiko-librarian}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}

{{include:opencode/veramiko-preview/librarian}}
