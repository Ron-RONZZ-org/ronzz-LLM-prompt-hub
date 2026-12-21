### Image staging in Open WebUI

1. Use `execute_code` (the Code Interpreter tool) to build the image. Write the
   file to `Path(UPLOAD_DIR) / "<name>.<ext>"` — `UPLOAD_DIR` is provided by
   the interpreter — and pass that path in `files_to_save` on the same call,
   for example `execute_code(code=..., files_to_save=[str(path)])`. The result
   returns `files[]` with the server-side `path`.
   - **If the user supplied a base image and asked for labels/annotations on top
     of it, do not redraw it.** Read it from `ATTACHMENTS` — the interpreter's
     list of the conversation's files (`[{"name", "path"}]`), not `UPLOAD_DIR`,
     which only holds files your own code wrote. Embed it unchanged and add
     only the labels; if it is missing, ask the user to re-attach it. See the
     overlay rule in the drawing contract.
   - **Continue the chat's existing figure.** `ATTACHMENTS` also carries what
     earlier turns produced, including figures made by another model. If the
     figure for this request already exists there, continue from that file
     (label, revise, or upload it) instead of rebuilding it from an older wiki
     file or redrawing it. When the user says "upload it", upload that
     artifact.
   - To inspect an SVG you generated, call `{{tool:mediawiki-mcp:get-file-content}}` with
     `format="both"` after `{{tool:mediawiki-mcp:upload-file}}`: it returns the raster
     and the XML. Do not upload a temporary PNG to the wiki for preview.
2. Pass `files[0].path` verbatim to `{{tool:mediawiki-mcp:upload-file}}`
   (`filepath=…`, `title=File:…`, `text=…`). Never guess a path: if `files[]`
   is missing, the file was not written under `UPLOAD_DIR` or was not listed
   in `files_to_save`. Do not paste the bytes into chat, and do not use
   `{{tool:mediawiki-mcp:upload-file-from-url}}` for internal URLs — the SSRF guard
   blocks them.
