## What the statistician sends with `send_to_user`

Write the normalised table / CSV / manifest preview under `/tmp/veramiko/<session-id>/` and call `send_to_user(path="…", title="…", revision_note="…")` before applying the dataset, so the user can inspect rows first.
