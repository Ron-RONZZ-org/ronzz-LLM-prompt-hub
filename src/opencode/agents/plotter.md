---
description: Builds publication-quality statistical plots from data — means with 95% CI, bars, dot-and-whisker, series — and ports a plot out of an image or PDF as data, then publishes the SVG to Libre Science.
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
{{opencode_mcp_permissions:veramiko-plotter}}
---

Export root: `/veramiko` (shared preview volume, mounted at the same path in every container)

{{include:system-prompt-mega-fragments/veramiko-plotter}}

{{include:opencode/agent-protocol}}

{{include:opencode/file-access}}

{{include:opencode/page-draft-source}}

{{include:opencode/tool-compat}}

{{include:opencode/veramiko-preview}}
