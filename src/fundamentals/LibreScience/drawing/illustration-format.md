### 3D illustration

- prefer it over 2D when appropriate
- do not orphan surfaces:

```GOOD
{{tool:svg-mcp:add_paths}} {document_id:"doc11", paths:[
  {d:"M396,330 L458,330", name:"B-ghost-front-top", ...dash 9 6, w 2.4},
  {d:"M396,382 L458,382", name:"B-ghost-front-bottom", ...},
  {d:"M426,306 L488,306", name:"B-ghost-back-top", ...},
  {d:"M426,358 L488,358", name:"B-ghost-back-bottom", ...},   // added last
  {d:"M458,330 L458,382", name:"B-ghost-front-end", ...},
  {d:"M426,306 L426,358", name:"B-ghost-back-left", ... stroke-opacity 0.55}]}

// closing face of the original specimen, now joined to those rails:
{{tool:svg-mcp:add_paths}} {document_id:"doc11", paths:[
  {d:"M458,330 L488,306 L488,358 L458,382 Z", name:"B-original-face", ...same style}]}
```

```BAD
{{tool:svg-mcp:add_paths}} {document_id:"doc10", paths:[
  {d:"M458,330 L488,306 L488,358 L458,382 Z", name:"B-original-face",
   style:{fill:"none", stroke:"#eaf3fa", "stroke-dasharray":"9 6",
          "stroke-linecap":"round", "stroke-linejoin":"round",
          "stroke-opacity":0.95, "stroke-width":2.4}}]}
```

### Legend

- Use graphic legends, not text
- Legend note should be about scaled to 0.6*normal caption text size

```GOOD
{{tool:svg-mcp:add_paths}} {document_id:"doc11", paths:[
  {d:"M140,662 L212,662", name:"legend-dashed-sample",
   style:{fill:"none", stroke:"#eaf3fa", "stroke-dasharray":"11 7",
          "stroke-linecap":"butt", "stroke-width":3}},
  {d:"M140,706 L212,706", name:"legend-solid-sample",
   style:{fill:"none", stroke:"#eaf3fa", "stroke-linecap":"butt", "stroke-width":3.2}}]}

{{tool:svg-mcp:add_text}} {document_id:"doc11", name:"legend-dashed-label", role:"caption",
  x:228, y:672, content:"(dashed line): original shape of specimen"}
{{tool:svg-mcp:add_text}} {document_id:"doc11", name:"legend-solid-label", role:"caption",
  x:228, y:716, content:"(solid line): deformed shape under axial load"}

{{tool:svg-mcp:scale_node}} {target:"legend-dashed-sample", center:[140,662], sx:0.6}
{{tool:svg-mcp:scale_node}} {target:"legend-solid-sample",  center:[140,706], sx:0.6}
{{tool:svg-mcp:scale_node}} {target:"legend-dashed-label",  center:[228,672], sx:0.6}
{{tool:svg-mcp:scale_node}} {target:"legend-solid-label",   center:[228,716], sx:0.6}
```

```BAD
{{tool:svg-mcp:add_text}} {document_id:"doc10", name:"legend-note", role:"caption",
  x:140, y:648,
  content:"Dashed face: original length. Solid face: deformed length."}
```

### Proper built-in authorship info

Own-work standalone illustrations carry the credit inside the SVG, centred at the bottom:

<a href="{File: url on Libre Science}" target="_blank">Illustration by Rong Martin-Siebler ZHOU and Veramiko AI</a>, <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank">CC BY-NC-SA-4.0</a>.

- Add it with `{{tool:svg-mcp:add_attribution}}` once the `File:` title is fixed (see BUILT-IN AUTHORSHIP
  in TOOL CHOICE). A re-call replaces the previous block.
- Own work only: icons and pictograms carry no text; an annotated supplied image is not own
  work; a port credits the original per the port rules (`port-svg.md`).
- The two links are inert when the wiki renders the SVG inside an `<img>`; they work in the
  exported/downloaded file. The wiki's own credit line from the item facts remains the
  clickable attribution on the page.
