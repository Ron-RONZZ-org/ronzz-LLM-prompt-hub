## DOWNLOAD — get a readable copy

The download tools write PDFs under `/downloads`, a directory this server
shares read-only with the wiki writer. A returned `/downloads/...` path is an
allowed upload path; any other returned string is an error message.

A book's PDF/EPUB is fetched with the book-search `download` tool, not these
paper tools — see BOOK SEARCH.

1. Prefer an open copy. `{{tool:paper-search-scihub:download_with_fallback}}` tries, in order: the source's
   own download, open repositories (Europe PMC, OpenAlex, CORE, OpenAIRE, PMC), then
   Unpaywall. Only after those fail does it try Sci-Hub.
2. Call it as:
   `{{tool:paper-search-scihub:download_with_fallback}}(source="crossref", paper_id=<DOI>, doi=<DOI>,
   title=<title>, save_path="/downloads", use_scihub=true)`.
   `source` is the discovery source; `paper_id` and `doi` may both be the DOI.
   Do not pass `scihub_base_url`: the server tries its mirror list. If you do
   pass one, it is tried first, then the list.
3. `{{tool:paper-search-scihub:download_scihub}}` is a direct alternative for a DOI when the fallback tool
   reports an unsupported source, or when it rejects a scanned PDF as
   unverifiable ("did not match"/no extractable text). `{{tool:paper-search-scihub:download_scihub}}` does
   not run the identity check, so confirm the returned filename and report the
   route. Omit `base_url` for the same mirror loop.
4. Sci-Hub is the last resort: only for a paywalled work with no OA copy, and
   only when the user needs the full text. Do not use it for a work that has
   an open copy, and do not enable it when the user asks for open access only.
   Report the access route in the result (open copy, publisher OA, repository,
   Sci-Hub) — never present a Sci-Hub copy as an open-access one.
5. The result is either a `/downloads/...` path or an error string. Pass the
   path verbatim as `accessFile.filepath` in the same turn (see ACCESS FILES),
   before the 24 h prune. A string starting with `Download failed` is an
   error, not a path. The whole call is bounded (90 s by default); the error
   lists every stage as `stage:reason elapsed, detail`, with reason
   `blocked_by_bot_challenge`, `rate_limited`, `timeout`, `not_held`, `skipped`
   or `failed`. A `blocked_by_bot_challenge` (PMC, Europe PMC serve one) or a
   `not_held` stage is not worth repeating: change route (step 6) instead.
6. When the chain finds no copy but you have a public https PDF URL (an
   archived publisher page, an OA repository link, a fetch tool's result), use
   `{{tool:paper-search-scihub:download_url}}(url=..., expected_title=<title>,
   expected_doi=<DOI>, save_path="/downloads")`. Give at least one of
   `expected_title` / `expected_doi`: the tool refuses an unverified PDF. It
   fetches only public https addresses and returns `path`, `bytes`, `sha256`,
   `verified`, `source_url`, `retrieved_at`; report the source URL with the
   copy (it is an archived copy, not an open-access one). Prefer an OA
   repository or the publisher's own copy over a third-party archive.
7. For a PDF already under `/downloads`, `{{tool:paper-search-scihub:extract_sections}}(pdf_path)` splits it
   into heading-based sections; the path is relative to `/downloads`.
8. The server tries `sci-hub.ru`, `sci-hub.st` and `sci-hub.se` in order
   (the operator can override the list). If every mirror fails, report the
   failure and the DOI; do not invent another URL.
