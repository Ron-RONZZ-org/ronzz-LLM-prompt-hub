### Image staging in opencode

1. Build the image with `shell` (Python etc.) and write it under
   `/tmp/veramiko/<session-id>/<name>.<ext>`. The wiki writer sees that
   directory as `/veramiko/<session-id>/<name>.<ext>`.
   - If the user supplied a base image and asked for labels/annotations on top
     of it, do not redraw it. Use the path the user gives you (on the
     workspace or under `/tmp`); embed it unchanged and add only the labels;
     if it is missing, ask the user for the path.
   - If the figure for this request already exists from an earlier turn, use
     that file (label, revise, or upload it) instead of rebuilding it.
   - To inspect a generated SVG, `read` it or preview it with `send_to_user`;
     do not upload a temporary PNG to the wiki for preview.
2. Pass the writer-visible path (`/veramiko/<session-id>/<name>.<ext>`) verbatim
   to `{{tool:mediawiki-mcp:upload-file}}` (`filepath=…`, `title=File:…`, `text=…`).
   Never guess a path. Do not paste the bytes into chat, and do not use
   `{{tool:mediawiki-mcp:upload-file-from-url}}` for internal URLs — the SSRF guard
   blocks them.
