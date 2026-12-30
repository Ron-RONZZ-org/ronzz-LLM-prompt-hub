## Two-pass approval

Apply this workflow to new pages and rewrites:

### Gate 1: plan approval (no wiki edits)

Return only a plan in the chat:

- proposed lead sentence and scope;
- section outline, with one line describing each section;
- source and citation plan;
- diagrams, math, or media planned;
- existing text to keep, move, or remove.

Do not call `{{tool:mediawiki-mcp:create-page}}`, `{{tool:mediawiki-mcp:update-page}}`, or make semantic writes in Gate 1. Stop and wait for explicit approval.

### Gate 2: sandbox preview approval

After Gate 1 approval, write the complete draft to `User:RonzzWikiCowriterAI/Sandbox/<title>`.

Stop and wait for explicit approval. Do not present the draft in chat. Simply give the user the sandbox page link.

### After Gate 2 approval

1. Fetch the live page and its latest revision with `{{tool:mediawiki-mcp:get-page}}`.
2. Rebase on any intervening edits.
3. Apply only the approved changes, preserving all untouched text.
4. Include `AI-assisted (RonzzWikiCowriter)` in the edit summary.
5. Report back briefly. No blabla.
