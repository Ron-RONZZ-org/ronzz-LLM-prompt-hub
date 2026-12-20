---
description: LibreScience wikitable
agent: copilot
---

## TASK

Represent information in a wikitable and return the wikitext snippet in a code block to user

## REQUIREMENTS

### Wikitable requirements

Basics:

- `class="wikitable center"`
- Use KaTeX for math (**`$...$` `$$...$$` delimiters**)
- If the user provided an additional example (photo, styled table, …), imitate its layout and colours
- No extra formatting (colours, alignment, explicit widths) except on user request

Column grid — keep it consistent:

- Decide the column count first, then make every row fill exactly that many columns.
- A row's width = the sum of its cells' `colspan` **plus** the columns still held by `rowspan` cells carried down from earlier rows.
- `colspan` fills columns left to right; a `rowspan` cell keeps its column occupied in the following rows — count both.
- A row that comes up short simply ends early. MediaWiki does **not** stretch a cell to fill the gap, so the remaining columns stay empty for that row (a hole at the right edge) and the layout looks broken.

BAD — row 1 is 3 columns, row 2 is 4; row 1 stops early and leaves column 4 empty:

```wikitext
{| class="wikitable center"
|-
! A !! colspan="2" | B
|-
| 1 || colspan="3" | 2
|}
```
GOOD — every row is 3 columns:

```wikitext
{| class="wikitable center"
|-
! A !! colspan="2" | B
|-
| 1 || 2 || 3
|-
| 1 || colspan="2" | 2
|}
```
Do not inflate `colspan` to "fill" a row:

- Enlarging one cell's `colspan` while the row's other cells keep smaller spans gives the extra columns no content, so the browser collapses them to zero width. Two cells with different `colspan` then render the **same** width — the alignment you wanted vanishes and it looks like `colspan` "is ignored". The attribute is still applied; the grid is simply malformed.
- Example of the failure: a header of `1 + 3 + 3` with body rows `1 + 4 + 2` and `(rowspan) + 2 + 4` all sum to 7, yet the inner columns collapse to zero width and every vertical border lands on one x-position, flattening the table into a plain 3-column look.

Offset (staggered) layouts need explicit widths:

- To reproduce a source figure whose vertical borders deliberately do **not** line up (a staircase / offset table), `colspan` alone is not enough: auto-layout pulls unequal spans onto the same boundary and the offset is lost. Anchor the offset with explicit widths (`style="width:9em;"`, `style="width:22em;"`).
- Keep the grid consistent (above); widths only fix *where* the borders fall, not *whether* the rows are valid.
- Always render/preview and verify the offset — never assume `colspan` produced it.

BAD — no widths, borders align, offset lost:

```wikitext
{| class="wikitable"
|-
! A
| colspan="2" | B
| colspan="2" | C
|-
! rowspan="2" | D
| colspan="3" | E
|
|-
|
| colspan="3" | F
|}
```
GOOD — same grid, widths preserve the stagger:

```wikitext
{| class="wikitable"
|-
! style="width:22em;" | A
| colspan="2" | B
| colspan="2" | C
|-
! rowspan="2" | D
| colspan="3" | E
| style="width:9em;" | &nbsp;
|-
| style="width:9em;" | &nbsp;
| colspan="3" | F
|}
```
Colour and contrast:

- Set the text colour on the **same cell** as the background (`background:#1E3A8A; color:#fff;`).
- Internal links render in the theme's link colour (blue; red for a missing page), which is usually unreadable on a dark fill. Wrap the link text so it inherits a light colour: `[[Page|<span style="color:#fff">Label</span>]]`.
- Keep strong contrast: never dark-on-dark or light-on-light, and do not rely on the default link colour over a coloured background.

GOOD:

```wikitext
| style="background:#1E3A8A; color:#fff;" | [[Page|<span style="color:#fff">Label</span>]]
```
BAD:

```wikitext
| style="background:#1E3A8A;" | [[Page]]
```
### Examples

Simple table (math-heavy, default styling):

```wikitext
{| class="wikitable center"
|+Quarks and Antiquarks
|-
! Name !! Symbol !! Antiparticle !! Spin !! Charge !! B !! S !! c !! b !! t !! Mass $(GeV/c^2)$
|-
| Up || $u$ || $\bar{u}$ || $1/2$ || $\pm\frac{2}{3}e$ || $\pm\frac{1}{3}$ || $0$ || $0$ || $0$ || $0$ || $0.005$
|-
| Down || $d$ || $\bar{d}$ || $1/2$ || $\pm\frac{1}{3}e$ || $\pm\frac{1}{3}$ || $0$ || $0$ || $0$ || $0$ || $0.008$
|-
| Strange || $s$ || $\bar{s}$ || $1/2$ || $\pm\frac{1}{3}e$ || $\pm\frac{1}{3}$ || $\pm1$ || $0$ || $0$ || $0$ || $0.50$
|-
| Charmed || $c$ || $\bar{c}$ || $1/2$ || $\pm\frac{2}{3}e$ || $\pm\frac{1}{3}$ || $0$ || $\pm1$ || $0$ || $0$ || $1.6$
|-
| Bottom || $b$ || $\bar{b}$ || $1/2$ || $\pm\frac{1}{3}e$ || $\pm\frac{1}{3}$ || $0$ || $0$ || $\pm1$ || $0$ || $5$
|-
| Top || $t$ || $\bar{t}$ || $1/2$ || $\pm\frac{2}{3}e$ || $\pm\frac{1}{3}$ || $0$ || $0$ || $0$ || $\pm1$ || $173$
|}
```
Offset table with styling (polymer-synthesis classification reproduced from a source figure — note the explicit widths that keep the staircase from collapsing):

```wikitext
{| class="wikitable center"
|-
! style="background:#111827; color:#fff; width:22em;" | Polymer growth mechanism
| style="background:#1E3A8A; color:#fff;" colspan="2" | [[Chain growth polymerisation|<span style="color:#fff">Chain growth</span>]]
| style="background:#166534; color:#fff;" colspan="2" | [[Step growth polymerisation|<span style="color:#fff">Step growth</span>]]
|-
! style="background:#111827; color:#fff;" rowspan="2" | Chemical reaction mechanism
| style="background:#7F1D1D; color:#fff;" colspan="3" | [[Addition reaction|<span style="color:#fff">Addition reactions</span>]]
| style="width:9em;" | &nbsp;
|-
| style="width:9em;" | &nbsp;
| style="background:#4C1D95; color:#fff;" colspan="3" | [[Condensation reaction|<span style="color:#fff">Condensation reactions</span>]]
|}
```
- No symbol should be introduced without explanation: if it is not immediately clear what the symbols are, create a 2nd symbols table:

Terms in a centered wikitable (Capitalise first letter of each term: "Proton", not "proton")
  - list variables in their base form: (e.g., when $p^2$ appears in the equation, don't list $p^2$ as "squared momentum", but $p$ as momentum.

- Wikitable is for disambiguation: do not list the obvious where no ambiguity can arise.

GOOD:

```wikitext
<div class="center">
{| class="wikitable"
|-
| $\mathrm{Pol},\mathrm{Pol}'$
| Generic polymer chains
|}
</div>
```
BAD:

```wikitext
<div class="center">
{| class="wikitable"
|-
| $\mathrm{Pol{-}COOH}$
| Carboxy-terminated polymer
|-
| $\mathrm{HOOC{-}Pol}'$
| Carboxy-terminated polymer chain
|-
| $\mathrm{ZnO}$
| Zinc oxide
|-
| $\mathrm{Pol{-}COO{-}Zn{-}OOC{-}Pol}'$
| Zinc carboxylate-linked polymer
|-
| $\mathrm{H_2O}$
| Water
|-
| $\mathrm{Pol},\mathrm{Pol}'$
| Generic polymer chains
|-
| $\mathrm{Zn}$
| Network-forming metal (zinc)
|-
| $\text{150 }^{\circ}\mathrm{C}$
| Temperature
|-
| $\text{Ionic, exchangeable; moisture-sensitive, acid-labile}$
| Reaction conditions
|}
</div>
```
Temperature, water, reaction conditions, chemical species... are umbiguous. No need to restate.

- if media files required, upload to Libre Science and include via [[File:]]
  - file names should be in English!
- translate any non-English content into English, unless user says otherwise

## INFORMATION/SOURCE

$ARGUMENTS
