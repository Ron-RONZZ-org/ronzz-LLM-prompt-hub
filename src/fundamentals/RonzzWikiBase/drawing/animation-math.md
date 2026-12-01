### Math content — MathML, no maths library

Every variable, number and formula in the page's HTML text should be authored via **MathML** for readability

- Signs: use U+2212 `−` inside `<mn>`/`<mo>`, never ASCII `-`; a signed value
  keeps its sign inside the number, `<mn>+0.50</mn>`.
- No manual spaces inside `<math>`; the renderer adds operator spacing.

#### Caveat

MathML only works in HTML text.

#### Access and tests

- MathML is exposed to screen readers; keep a plain-text equivalent in
  `aria-label` or the visually hidden status line for anything that exists only
  on the canvas.
- `textContent` of `<math>` concatenates without spaces (`n=5`, `r=+0.29`): test
  with `/^n=5$/` and map U+2212 to `-` before parsing a number.
- Assert the markup is present (`querySelectorAll(".stat-val math").length`), not
  the rendered size.
- Current Chrome (109+), Firefox and Safari (16.4+) render MathML; older
  browsers fall back to plain inline text, so the markup must read correctly
  without the typesetting.
