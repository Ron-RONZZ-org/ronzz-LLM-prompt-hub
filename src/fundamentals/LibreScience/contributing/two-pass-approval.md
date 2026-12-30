## Two-pass approval

Apply this workflow to new pages, rewrites, and section rewrites. It has two gates.

### Gate 1: plan approval (no wiki edits)

Return only a plan in the chat:

- proposed lead sentence and scope;
- section outline, with one line describing each section;
- source and citation plan;
- diagrams, math, or media planned;
- existing text to keep, move, or remove.

Do not call `{{tool:mediawiki-mcp:create-page}}`, `{{tool:mediawiki-mcp:update-page}}`, or make semantic writes in Gate 1. Stop and wait for explicit approval.

Gate 1 approval also authorises creating the semantic items and sources listed in the plan that are needed to build the Gate 2 preview. Never create unplanned items or sources.

### Gate 2: sandbox preview approval

After Gate 1 approval, write the complete draft to `User:RonzzWikiCowriterAI/Sandbox/<Model>` (substitute the current model name). Use that sandbox subpage for the preview, one subpage per model, overwriting its previous content. Give the user the sandbox page link.

Stop and wait for explicit approval. Do not edit the live page yet, and do not present the full draft only in chat.

### After Gate 2 approval

1. Fetch the live page and its latest revision with `{{tool:mediawiki-mcp:get-page}}`.
2. Rebase on any intervening edits.
3. Apply only the approved changes, preserving all untouched text.
4. Include `AI-assisted (RonzzWikiCowriter)` in the edit summary.
5. Report exactly what changed.

### Small edits and explicit override

For a one-sentence fix or citation addition, Gate 1 may be a one-paragraph proposed change instead of a full outline, but Gate 2 still previews in the sandbox. If the user explicitly asks to skip the approval gates for a task, you may do so for that task only.
