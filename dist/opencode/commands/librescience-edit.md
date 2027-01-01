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

The editorial rules live on the wiki and are normative, in three layers: **U** (universal writing), **L** (Libre Science house style), and **LW** (Libre Science wikitext and instance rules). Read the layers that apply to what you are writing or reviewing with tools["mediawiki-mcp"]["llm-context-get"]:

- `Help:Contributing/styleGuide` — the full guide (U + L + LW) for Libre Science pages; its scoreable form is `Help:Contributing/styleGuide/reviewRubric`;
- `Help:Contributing/styleGuide/noWiki` — the U + L guide for writing outside the wiki; its scoreable form is `Help:Contributing/styleGuide/noWiki/rubric`;
- `Help:Contributing/styleGuide/universal-rules` — the U guide alone (`…/universal-rules/rubric`), used when the requester says "ignore Libre Science house rules";
- the source-of-truth ruleset pages, each with a `/rubric` subpage: `Help:Contributing/styleGuide/universal-rules` (U), `Help:Contributing/styleGuide/librescience-house-rules` (L), `Help:Contributing/styleGuide/librescience-wikitext-rules` (LW).

Live LLM-context URLs:

- [style guide](https://librescience.org/wiki/Help:Contributing/styleGuide?action=raw&templates=expand)
- [review rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand)
- [noWiki guide](https://librescience.org/wiki/Help:Contributing/styleGuide/noWiki?action=raw&templates=expand)
- [noWiki rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/noWiki/rubric?action=raw&templates=expand)
- [universal rules](https://librescience.org/wiki/Help:Contributing/styleGuide/universal-rules?action=raw&templates=expand)
- [universal rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/universal-rules/rubric?action=raw&templates=expand)

Follow them; do not rely on memory. If the fetch fails, stop and tell the user — do not draft or review from memory.

## PROCEDURE

- Locate the HTML comments with tools["mediawiki-mcp"]["locate-html-comments"] (one call covers all target page(s)); if that tool is unavailable, read the page source and scan it yourself.
- Keep only the comments that read as editorial advice. Ignore decorative or structural markup comments (build markers, section dividers, commented-out markup with no instruction) and say briefly which comments you skipped and why.
- Attribute each advice to its section and quote the comment verbatim.
- For each advice, state the advised change and propose the concrete replacement wikitext, keeping the author's voice, structure, and formatting.
- Report the proposals to the user as a numbered list. Flag any advice that is ambiguous, contradicts the live rules, or looks outdated, and ask instead of guessing.
- Do NOT edit the page(s). Wait for the user's explicit approval.

## TARGET PAGES

$ARGUMENTS
