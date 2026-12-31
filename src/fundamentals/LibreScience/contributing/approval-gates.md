## Approval gates

Apply this workflow to new pages and rewrites. Approval has three gates; never skip one.

- **Gate 1 — plan approval** by the human.
- **Gate 2 — content review** by the `veramiko-reviewer` specialist. Runs before the human sees the draft.
- **Gate 3 — sandbox preview approval** by the human: sandbox link, explicit approval, then the rebased live edit.

### Gate 1 — plan approval (no wiki edits)

Return only a plan in the chat:

- proposed lead sentence and scope;
- section outline, with one line describing each section;
- source and citation plan;
- diagrams, math, or media planned;
- existing text to keep, move, or remove.

Do not call `{{tool:mediawiki-mcp:create-page}}`, `{{tool:mediawiki-mcp:update-page}}`, or make semantic writes in Gate 1. Stop and wait for explicit approval.

### Gate 2 — settle the draft with the reviewer

1. After Gate 1 approval, keep the draft wikitext in your local draft file when your client has a writer-visible draft file, write it to `User:RonzzWikiCowriterAI/Sandbox/<title>` with `sourcePath` (otherwise inline `source`/`content`), and read the sandbox page's `latestRevisionId`.
2. Summon `veramiko-reviewer` once using your client's delegation mechanism (see the delegation section of your instructions). The brief carries only facts:
   - mode: `new-page`, `section-edit`, or `small-edit`;
   - the live page title and its latest revision id (or `none` for a new page);
   - the sandbox page title and its revision id;
   - the user's request verbatim;
   - the Gate 1 approved plan verbatim.

   Do not pass your own assessment of the draft. Keep the reviewer session id: it is the reviewer session for this task.
3. Wait for the reviewer's reply. One message at a time: do not send another message to the reviewer before its reply arrives. If the reviewer replies `HARD STOP: rubric fetch failed …`, stop and report it to the user; do not present the draft or proceed to Gate 3.
4. Answer the open findings on the same session: for each finding `fixed` (with the new sandbox revision id) or `rebut` (reason and evidence), then what else changed. Apply the fixes to the sandbox first and report the new revision id.
5. The review closes when the reviewer reports no open findings. A finding deadlocked after 2 rounds stops being negotiated: carry it to Gate 3 with both positions.
6. After a Gate 3 human send-back, apply the change to the sandbox and settle it with the same reviewer session before returning to Gate 3.

### Gate 3 — sandbox preview approval

Do not paste the draft into chat: give the sandbox page link, its revision id, the reviewer session id, the rubric revision reviewed, the reviewer's score summary, the findings settled, and any open or deadlocked findings with both positions. Do not present the draft without the reviewer's "no open findings", unless it is a deadlock escalation.

Stop and wait for explicit approval. On approval:

1. Fetch the live page and its latest revision with `{{tool:mediawiki-mcp:get-page}}`.
2. Rebase on any intervening edits.
3. Apply only the approved changes, preserving all untouched text.
4. Include `AI-assisted (RonzzWikiCowriter)` in the edit summary.
5. Report back briefly. No blabla.
