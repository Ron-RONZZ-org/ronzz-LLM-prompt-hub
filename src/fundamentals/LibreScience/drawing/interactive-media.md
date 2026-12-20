## MEDIA FROM THE WEB — Commons and URLs in an interactive page

An interactive figure can show a real image (a photograph, map, portrait,
painting) by hosting it **on the wiki**: upload the source image as its own
`File:` with the source's licence facts, then reference it from the page. The
frame CSP allows `img-src` only `data:` and the wiki origin — a Commons or
third-party URL written into the page is blocked.

1. **Find it.** `{{tool:mediawiki-mcp:image-search}}(query=…, thumb_width=…)` returns
   `title` (`File:…`), `fileUrl`, `thumbUrl`, `width`/`height`, `license`,
   `author`, `credit` and `pageUrl`. Prefer the **`thumbUrl`** rendition (a
   smaller file loads faster in the frame); for a plain URL from the user, it
   must be the direct image URL — a Commons `/wiki/File:…` page is HTML.
2. **Check the licence before uploading.** Compare the source licence with the
   page's licence (our own work is CC BY-NC-SA 4.0, `Q613`):
   - **compatible** — public domain, CC0, CC BY, CC BY-NC, CC BY-NC-SA: upload
     it with the source's licence on the File page;
   - **incompatible or unclear** — CC BY-SA, CC BY-NC-ND, all rights reserved,
     or no licence shown: **stop and ask the user** before uploading, naming
     the file and its licence, and offer the options: (a) publish under the
     source's licence, (b) draw an own-work SVG instead of using the image,
     or (c) another image. Never downgrade the licence silently.
3. **Upload it as its own `File:`** with
   `{{tool:mediawiki-mcp:upload-file-from-url}}(url=<thumbUrl or fileUrl>,
   title="File:<Kebab-case>.<ext>", text="<one sentence>\nSource: <pageUrl>\n\n{{#image-facts:}}",
   description=…, license=<the SOURCE licence's Q-id>, author=<the source's author
   string>, sourceUrl=<pageUrl>, licenseInfo=<attribution text the licence requires>)`.
   Resolve the Q-id from `{{tool:mediawiki-mcp:embeddable-describe-entity-type}}(kind="image-facts")`
   (label → Q-id map), `{{tool:mediawiki-mcp:wikibase-search-entities}}` as the fallback —
   never invent a Q-id. The File's licence is the **source's**, not `Q613`;
   `author` is the source's author string, not `Q147`/`Q4568`. The tool fetches
   the bytes server-side (SSRF-guarded) — do not pass an internal URL. Check
   first with `{{tool:mediawiki-mcp:get-file-info}}(title="File:<Name>.<ext>")`: an
   existing file is kept; `{{tool:mediawiki-mcp:update-file-from-url}}` is only for a
   deliberate new revision of the same media.
4. **Reference it in the page** as
   `https://librescience.org/wiki/Special:Redirect/file/<Name>.<ext>` (or the
   root-relative `/wiki/Special:Redirect/file/<Name>.<ext>`) in `<img src=…>` or
   an SVG `<image href=…>`. Keep the aspect ratio from `width`/`height`, give
   `alt` text, and do not hotlink any other origin.
5. **Credit it.** The File page carries the source's author, licence and URL
   through `{{#image-facts:}}`; put a short caption credit (author + licence)
   next to the image in the page. Do not hand-roll the animation's own
   authorship line — the wiki injects it.
6. **Validate.** A URL on a foreign origin is a blocked request and a broken
   image: check `{{tool:playwright:browser_console_messages}}` and `{{tool:playwright:browser_network_requests}}` for a
   CSP violation and fix the URL. Confirming the image loads is part of
   VALIDATION.

Do not upload the animation's HTML as a `File:` (an animation is an
`Animation:` page); only the source media is a `File:`.
