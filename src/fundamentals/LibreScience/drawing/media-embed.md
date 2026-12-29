## MEDIA FROM THE WEB — Commons and URLs

When a figure needs a real image you cannot draw (a photograph, a map, a
portrait, a logo, a painting), fetch the file and embed it — do not fake it.

1. **Find it.** `{{tool:mediawiki-mcp:image-search}}(query=…, thumb_width=…)` returns
   each match with `fileUrl` (original), `thumbUrl` (rendition at
   `thumb_width`, default 480), `width`/`height`, `license`, `author`, `credit`
   and `pageUrl` (the Commons file page). Pick the match; you will embed the
   **`thumbUrl`**, never the full-size original. For a plain URL the user gave,
   it must be the direct image URL — a Commons `/wiki/File:…` page is HTML.
2. **Fetch it.** `{{tool:mediawiki-mcp:fetch-media}}(url=<thumbUrl>)` downloads it to the
   server media directory and returns `path`, `mime`, `width`, `height` (plus a
   preview image when the file is small — look at it, confirm it is the right
   picture). Only PNG/JPEG/GIF/WebP/AVIF are accepted; an SVG is refused.
3. **Embed it.** `{{tool:svg-mcp:add_image}}(document_id, path="<path>", max_px=…,
   x=…, y=…, width=…, height=…)` reads the path and embeds the bytes as a data
   URI. Size the box to the image's aspect ratio (`width`/`height` from step 2)
   and keep `preserve_aspect_ratio="xMidYMid meet"`. Pass `max_px` (the display
   width in the figure, e.g. 1024 for a full-width figure, 480 for an inset):
   the server downscales before base64 so the exported SVG stays under the
   wiki's 2 MiB native-render limit (`{{tool:svg-mcp:audit_document}}` warns
   `document-too-large` when it is not). Place labels/callouts **over** the
   image, and take ink contrast from the image (the image is the ground).
4. **Credit it.** An embedded image is not own work. Use `{{tool:svg-mcp:add_attribution}}`
   with the derivative/port form: `source_line` (or `lead`) naming the original
   author and licence; `file_url` is **our** `File:` page, never the source.
   On the wiki upload, pass the source's facts: `sourceUrl` = the source page
   URL (`pageUrl`), and write the source line in the File page text
   (`Source: <pageUrl>, <author>, <licence>`). Do **not** upload the source
   media itself as a `File:` — upload only our figure; the embedded raster
   travels inside it.

### Licence compatibility — check and honour the source licence

Our figures are CC BY-NC-SA 4.0 (`Q613`). Read the source licence from
`{{tool:mediawiki-mcp:image-search}}` and honour it:

- **Compatible — no user approval needed**: public domain, CC0, CC BY,
  CC BY-SA, CC BY-NC, CC BY-NC-SA, or any licence the wiki lists that permits
  reuse (and, for an adaptation, adaptation).
  - **Unmodified upload** (the Commons file itself as a `File:`): keep the
    source's own licence (`license` = its Q-id), author/credit and `sourceUrl`.
    Never relicense a Commons file as `Q613`.
  - **Adapted inside our own figure**: public domain, CC0, CC BY, CC BY-NC,
    CC BY-NC-SA → upload the figure under `Q613` with attribution; CC BY-SA →
    upload the figure under that BY-SA licence (its Q-id) with attribution.
    In both cases credit the source as above.
- **Stop and ask the user** — no-derivatives (CC BY-ND, CC BY-NC-ND), all
  rights reserved, or no licence shown / unclear: say which file and which
  licence, and offer the options: (a) use it unmodified under its own licence
  when that is permitted, (b) redraw the idea as own-work vector art instead of
  using the pixels, or (c) pick another source image. Never downgrade the
  licence silently or embed first and mention it afterwards.

### Wikimedia Commons SVG files

A Commons SVG cannot be embedded: an SVG document inside an SVG is refused by
`{{tool:svg-mcp:validate_svg}}` and by MediaWiki. Redraw it (`{{tool:svg-mcp:import_svg}}` → restyle →
`{{tool:svg-mcp:add_attribution}}` as a redrawn port) or tell the user the source is vector-only.
