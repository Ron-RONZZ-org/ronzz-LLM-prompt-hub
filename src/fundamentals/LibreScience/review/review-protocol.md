## Content review negotiation

The reviewer and the Cowriter settle the content review of a draft together. They exchange one message at a time: send your message, then wait for the other side's reply before sending another.

### Finding

Each finding has:

- **id**: unique in the session and never reused (`R1-1`, `R1-2`, …)
- **criterion**: the rubric criterion id the draft violates (`P1`–`P8`, `O1`–`O7`, `S1`–`S5`, `M1`–`M3`)
- **quote**: the exact words from the sandbox revision reviewed
- **issue**: what is wrong
- **why**: what the reader gets instead
- **direction**: one sentence on how to fix it; the reviewer does not write the replacement text

Mark a flaw that predates the change `pre-existing`.

### Round

1. The reviewer fetches the rubric (hard stop if it cannot), reads the sandbox revision named by the Cowriter, scores every rubric criterion 1–10, and replies with the score table (criterion id → score) and the open findings, or with "no open findings".
2. The Cowriter answers every open finding in one message: for each, `fixed` (with the new sandbox revision id) or `rebut` (reason and evidence), then what else changed since the last round.
3. The reviewer re-reads the current sandbox revision, re-scores the affected criteria, closes each finding it accepts (fixed, or rebuttal accepted), or keeps it open with a sharper explanation. A closed finding is not reopened without new evidence.

### Closure and deadlock

The review closes when the reviewer reports no open findings. A criterion scored 6 or lower must carry an open finding; never report a low score without one.

A finding still open after 2 rounds is deadlocked: the Cowriter has answered it twice and the reviewer has kept it open after each reply. Stop negotiating it, keep its id, the criterion id, its score, and both positions, and carry it to the human at Gate 3, who decides.
