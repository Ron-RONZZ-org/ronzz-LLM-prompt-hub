---
description: Edit page(s) per the advices written in HTML comments
agent: veramiko-editor
---

## TASK

Apply the advices written in editorial HTML comments on the target page(s). An advice is a wikitext comment:

```wikitext
<!-- advice text -->
```

Propose the solution first: this command reports proposals and does not edit the page(s).

{{include:LibreScience/editorial/live-rules}}

## PROCEDURE

- Locate the HTML comments with {{tool:mediawiki-mcp:locate-html-comments}} (one call covers all target page(s)); if that tool is unavailable, read the page source and scan it yourself.
- Keep only the comments that read as editorial advice. Ignore decorative or structural markup comments (build markers, section dividers, commented-out markup with no instruction) and say briefly which comments you skipped and why.
- Attribute each advice to its section and quote the comment verbatim.
- For each advice, state the advised change and propose the concrete replacement wikitext, keeping the author's voice, structure, and formatting.
- Report the proposals to the user as a numbered list. Flag any advice that is ambiguous, contradicts the live rules, or looks outdated, and ask instead of guessing.
- Do NOT edit the page(s). Wait for the user's explicit approval.

## TARGET PAGES

{{target_page}}
