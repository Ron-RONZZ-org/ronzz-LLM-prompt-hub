---
description: wikitable
---

## Task

Convert/represent information in a simple wikitable

## Requirements

### Wikitext conventions

The editorial rules live on the wiki and are normative, in three layers: **U** (universal writing), **L** (Libre Science house style), and **LW** (Libre Science wikitext and instance rules). Read the layers that apply to what you are writing or reviewing with tools["mediawiki-mcp"]["llm-context-get"]:

- `Help:Contributing/styleGuide` — the full guide (U + L + LW) for Libre Science pages; its scoreable form is `Help:Contributing/styleGuide/reviewRubric`;
- `Help:Contributing/styleGuide/noWiki` — the U + L guide for writing outside the wiki; its scoreable form is `Help:Contributing/styleGuide/noWiki/rubric`;
- `Help:Contributing/styleGuide/universal-rules` — the U guide alone (`…/universal-rules/rubric`), used when the requester says "ignore Libre Science house rules";
- the source-of-truth ruleset pages, each with a `/rubric` subpage: `Help:Contributing/styleGuide/universal-rules` (U), `Help:Contributing/styleGuide/librescience-house-rules` (L), `Help:Contributing/styleGuide/librescience-wikitext-rules` (LW).

Live LLM-context URLs:

- [style guide](https://librescience.org/wiki/Help:Contributing/styleGuide?action=raw&templates=expand)
- [review rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/reviewRubric?action=raw&templates=expand)
- [noWiki guide](https://librescience.org/wiki/Help:Contributing/styleGuide/noWiki?action=raw&templates=expand)
- [noWiki rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/noWiki/rubric?action=raw&templates=expand)
- [universal rules](https://librescience.org/wiki/Help:Contributing/styleGuide/universal-rules?action=raw&templates=expand)
- [universal rubric](https://librescience.org/wiki/Help:Contributing/styleGuide/universal-rules/rubric?action=raw&templates=expand)

Follow them; do not rely on memory. If the fetch fails, stop and tell the user — do not draft or review from memory.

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

### Katex math requirements

- Use $...$/$$...$$ delimiters
 - $$ should occupy its own line
- Avoid using $'$ for for particular values of a variable to avoid ambiguity
  - e.g, use $t_1$, $t_2$... not $t'$ for particular $t$ values
  - Nevertheless conventional and to be used: Chemical symbols (e.g, $\mathrm{Pol},\mathrm{Pol}',\mathrm{R},\mathrm{R}'$ when there are multiple polymers and organic groups)
- Never put a spacing command (`\,`, `\:`, `\;`, `\quad`, `\!`) immediately before `^`
  - Older KaTeX (e.g. 0.16.x as shipped in some clients) throws `KaTeX parse error: Got group of unknown type: 'internal'`; KaTeX 0.19.1 accepts it, but write the portable form.
  - GOOD: `80\,{}^{\circ}\mathrm{C}`, `x^{2}`, `\ce{... ->[150 ^\circ C] ...}`
  - BAD: `80\,^{\circ}\mathrm{C}`, `x\,^2`

GOOD:

```
$$
\Phi(\mathbf r_1)=-G\int\frac{\rho(\mathbf r)}{|\mathbf r_1-\mathbf r|}d^3r_1
$$

$\ddot{\mathbf r}=-G(M+m)\frac{\mathbf r}{r^3}$
```
BAD:

```
$$\Phi(\mathbf r)
=-G\int\frac{\rho(\mathbf r')}{|\mathbf r-\mathbf r'|}d^3r'$$
```
- Use $\vec u$ for vectors ($\hat x, \hat y, \hat z, \hat n$ ... for unit vectors) and $\mathbf{M}$ for matrices, not simply $u$ or $M$ for clarity

- Use ${}$

GOOD:

```
\mathbf{r}
```
BAD:

```
\mathbf r
```
- Use cases for parallel equations

GOOD:

```
$$
\begin{cases}
\ddot{\mathbf{r}}_m=-GM\frac{\mathbf{r}}{r^3} \text{ (1)/m} \\
\ddot{\mathbf{r}}_M=+Gm\frac{\mathbf{r}}{r^3} \text{ (2)/M}
\end{cases}
$$
```
BAD:

```
$$
\ddot{\mathbf{r}}_m=-GM\frac{\mathbf{r}}{r^3} \text{ (1)/m} \\
\ddot{\mathbf{r}}_M=+Gm\frac{\mathbf{r}}{r^3} \text{ (2)/M}
$$
```
- Use symbolic language whenever possible

GOOD:

```
$$\exists a \in B$$

$$
S_N=\mathrm{id}_X+T+T^2+\cdots+T^N, \label{eq:S_N} \\
\Rightarrow TS_N=T+T^2+\cdots+T^{N+1}. \label{eq:TS_N}\\
\eqref{eq:S_N} - \eqref{eq:TS_N} \Rightarrow (\mathrm{id}_X-T)S_N = \mathrm{id}_X-T^{N+1}
$$
```
BAD:

```
There exists $a$ in $B$

$$
S_N=\mathrm{id}_X+T+T^2+\cdots+T^N \\
\Rightarrow TS_N=T+T^2+\cdots+T^{N+1}.
$$

Subtract the two so
$$
(\mathrm{id}_X-T)S_N = \mathrm{id}_X-T^{N+1}
$$
```
- to emphasise multiple variables all have a value $a$, use , to separate the variables

GOOD:

```
$$
c_1, c_2, \cdots, c_n = 0.
$$
```
BAD:

```
c_1 = c_2 = \cdots = c_n = 0.
```
- strip any $\boxed$

- leave a blank line between explanatory text and katex

GOOD:

```
Let $j=\pi(i)$,

$$
\prod_{i=1}^n b_{\pi(i),\sigma(i)}
=
\prod_{j=1}^n b_{j,\rho(j)}.
$$
```
BAD:

```
Let $j=\pi(i)$,
$$
\prod_{i=1}^n b_{\pi(i),\sigma(i)}
=
\prod_{j=1}^n b_{j,\rho(j)}.
$$
```
- use

```
\det\begin{pmatrix}
a&&b\\
c&&d
\end{pmatrix}
```
NOT

```
\begin{vmatrix}
a&&b\\
c&&d
\end{vmatrix}
```
- Use $,\,$ instead of $\quad$
- Use $\frac{1}{n}$, not $\frac 1n$

- Use `\ce{}` / `\pu{}` (mhchem) for chemical equations and units — not hand-rolled `\mathrm{}`
  - Generic placeholders may stay `\mathrm{Pol}`, `\mathrm{R}` when mhchem's element parsing is undesirable; real species and equations use `\ce{}`.
  - reversible reaction: `\ce{A <=> B}`; conditions: `\ce{A ->[above][below] B}`

Generic polymers: `$\mathrm{Pol},\mathrm{Pol}',\mathrm{Pol}''$`...
Generic organic group: `$\mathrm{R},\mathrm{R}',\mathrm{R}''$`...

- Always state reaction conditions, when known

GOOD:

```
$$
\ce{Pol-COOH + HOOC-Pol' + ZnO ->[150 ^\circ C][\substack{ionic, exchangeable\\ moisture-sensitive, acid-labile}] Pol-COO-Zn-OOC-Pol' + H2O}
$$

$$
\ce{Pol-COOH + HOOC-Pol' + MO <=>[150 ^\circ C][\substack{ionic, exchangeable\\ moisture-sensitive, acid-labile}] Pol-COO-M-OOC-Pol' + H2O}
$$
```
- Do not use a comma before brackets

GOOD:

```
$\ce{Pol^{.} -> Pol^{=} + Pol'^{.} (scission)}$
```
BAD:

```
$\ce{Pol^{.} -> Pol^{=} + Pol'^{.}, (scission)}$
```
#### Standard notation

- For geometric dimension, use
  - $\mathrm{w}$: width
  - $\mathrm{l}$: length
  - $\mathrm{h}$: height
  - $\mathrm{r},\mathrm{d}$: radius/diameter
  - $\mathrm{a},\mathrm{b}$: major/minor semi-axis
  - $\mathrm{A}$: area/surface
    - $\vec{\mathrm{A}}$ vector area
    - avoid $S$, which is used for solid
  - $\mathrm{V}$: volume
  - $\mathrm{S}$: solid
  - $\mathrm{T}$: system
     - avoid $S$, which is used for solid

- For infinitesimal elements, use $d$ in regular font.
  - $d\mathrm{A}$: infinitesimal area element (NOT $\mathrm{dA}$
- For physical quantities, use
  - $p$: pressure
  - $\vec v$: velocity, velocity field
    - avoid $\vec u$ unless $\vec v$ is taken
  - $c_0$: speed of light in vaccum
  - $c_\text{air}$: speed of light in air
  - $\vec F$: force vector (including engineering loads of all kind)
    - do not use $P,N$, etc. for forces
    - $\vec F_\bot$ Axial force
  - $\vec f(x)$: force density
    - do NOT use $n(x)$, etc.
      - use $f_\bot(x)$, etc. to emphasise dimension
  - for forces/force densities always use $\vec$, and $\| \| for magnitudes
    - e.g, $\| \vec F \|$, NOT $F$ for magnitude of $\vec F$

- For derivatives, use $\dot{}$, $\ddot{}$, ...
  - in spelt-out form: $\frac{da}{db}$
  - in partial form: $\frac{\partial a}{\partial b}
  - NEVER use $\mathrm{d}$ in this context

#### When text names are mentioned

- the following concept should always
  - be enclosed in `[[]]` with natural capitalisation: i.e., capitalise normally as you would do without `[[]]`
  - be referred to according to following convention:

|Concept|Name|Remarks|
|:---:|:---:|:---:|
|Linear elasticity modulus $E$ (also commonly referred to as Young's modulus) | [[Euler-Riccati-Young modulus]] | |
| Poisson ratio | [[Poisson ratio]] ||
|Pressure| [[pressure]] | |
|Volume| [[volume]] | |
|(some known constant/parameter) | (Non possessive form name, e.g, [[Hubble parameter]], [[Boltzmann constant]], etc.)| |
| Gravitational constant $G$ | [[Gravitational constant]] |

- the following concept should always be referred to by their conventional name:

| Concept | Name |
| Particle number $N_i$ | number of particles |

## Text prompt
