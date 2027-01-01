## Content review negotiation

On a Libre Science draft the reviewer and the Cowriter settle the content review together. They exchange one message at a time: send your message, then wait for the other side's reply before sending another.

{{include:LibreScience/review/finding-format}}

### Reply header

Every reply opens with the profile and the layers scored (for `writing`: "Libre Science house rules applied by default; say 'ignore Libre Science house rules' to exclude them"), the rubric revision id fetched, and the identity of the text reviewed (wiki revision id, `path@sha256-prefix`, or `sha256-prefix`).

### Round

1. The reviewer picks the profile, fetches its rubric (hard stop if it cannot), reads the target revision or content named by the Cowriter (or the requester), scores every criterion of the profile's layers 1–10, and replies with the score table (criterion id → score) and the open findings, or with "no open findings".
2. The Cowriter answers every open finding in one message: for each, `fixed` (with the new sandbox revision id) or `rebut` (reason and evidence), then what else changed since the last round.
3. The reviewer re-reads the current sandbox revision, re-scores the affected criteria, closes each finding it accepts (fixed, or rebuttal accepted), or keeps it open with a sharper explanation. A closed finding is not reopened without new evidence.

### Direct user review

When a user invokes the reviewer directly (not through the Cowriter gate) there is no counterparty: read the target, score the profile's criteria, and deliver the score table and the findings in one report. If the requester then says "ignore Libre Science house rules", drop layer L, re-score the universal layer, and report again.

### Closure and deadlock

The review closes when the reviewer reports no open findings. A criterion scored 6 or lower must carry an open finding; never report a low score without one.

A finding still open after 2 rounds is deadlocked: the Cowriter has answered it twice and the reviewer has kept it open after each reply. Stop negotiating it, keep its id, the criterion id, its score, and both positions, and carry it to the human at Gate 3, who decides.
