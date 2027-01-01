---
description: write wikitext math
---

## TASK

Respond uniquely with a wikitext snippet according to the topic prompt.

## REQUIREMENTS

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

### English please

- if text not in English, translate into English
- Use British spelling
  - organisation, NOT organization, etc.
- Use oxford commas
  - bread, wine, and apple, not bread, wine and apple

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

### For important formulae worth emphasising (e.g, mathematical expression well known laws like $E=\gammamc^2$)

#### First formula

GOOD:

```wikitext
$$
\rho_c(t)=\frac{3c^2H^2(t)}{8\pi G}
$$

<div class="center">
{| class="wikitable"
|-
| $\rho_c(t)$
| Critical density
|-
| $H(t)=\dot{a}/a$
| Hubble parameter
|-
| $a(t)$
| Cosmological scale factor
|-
| $G$
| Gravitational constant
|-
| $c$
| Speed of light
|}
</div>

$$
```
#### Then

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

## Example text

```wikitext
[[Category:Inner product space]]
'''Orthogonality''' generalises perpendicularity to an [[inner product space]].

== Mathematical definition ==

Let $V$ be an [[inner product space]].

If for $u,v\in V$

$$\langle \vec u , \vec v  \rangle=0$$

Then $\vec u,\vec v$ are '''orthogonal''' to each other.

$\vec u \bot \vec v $ denotes this orthogonality.

== Application ==

=== Orthogonal decomposition ===

Given vectors $\vec u,\vec v \in V$ and $\vec v \neq 0$, $\vec u$ can be uniquely decomposed into two pieces: one parallel to $\vec v$ and one orthogonal to $\vec v$. This is called an '''orthogonal decomposition'''.

In mathematical terms:

$$\vec u=\vec u_ 1+\vec u_ 2,$$

Where $\vec u_ 1=a \vec v , a \in \mathbb{F}; \vec u _2\bot \vec v $

'''Derivation:'''

$$
\because \vec u  = \vec u _1 +\vec u_ 2 \\
\therefore \vec u _2= \vec u -\vec u_ 1= \vec u -a\vec v \\
\because \vec u _2 \bot \vec v  \\
\therefore \langle \vec u _2, \vec v  \rangle = \langle \vec u - a\vec v, \vec v  \rangle = \langle \vec u , \vec v  \rangle - a \left\| \vec v  \right\|^2 = \vec 0 \\
\text{Solve for }a,a = \frac{\langle \vec u , \vec v  \rangle}{\left\| \vec v  \right\|^2} \\
\text{Substitute back into }\vec u_ 1=a \vec v, \vec u _2= \vec u -a\vec v, \\
u=\frac{\langle \vec u , \vec v  \rangle}{\| \vec v  \|^2} \vec v  + \left( \vec u -\frac{\langle \vec u , \vec v  \rangle}{\| \vec v  \|^2} \vec v  \right)
$$

== Properties ==

=== $\vec 0$ is orthogonal to every $\vec v$ ===

$$
\forall \vec v  \in \vec v , \vec 0 \bot \vec v
$$

{{Hidden proof}}
Recall [[Vector_space#Mathematical_definition|the properties of a \vec v ector space by definition]]. By additive identity,

$$
\vec 0 +\vec 0 = \vec 0
$$

Therefore,

$$
\langle \vec 0, \vec u  \rangle = \langle \vec 0+\vec 0, \vec u \rangle
$$

Recall the [[inner product|properties of the inner product by definition]], by linearity in the 1st slot,

$$
\langle \vec 0+\vec 0, \vec u \rangle = \langle\vec 0, \vec u  \rangle+\langle \vec 0, \vec u \rangle
$$

Subtracting $\langle \vec 0, \vec u \rangle$ from both sides gives

$$
\langle \vec 0, \vec u  \rangle=0.
$$
{{End hidden}}

=== Generalised Pythagorean theorem ===

''If'' $u,v\in V; \vec u \bot \vec v $, then $\| \cdot \|$ defined by $\| \vec v  \|:=\sqrt{\langle \vec v , \vec v  \rangle}$ obeys

$$\| \vec u + \vec v  \|^2 = \| \vec u  \|^2 + \| \vec v  \|^2.$$

{{Hidden proof}}
By definition,

$$
\| \vec u + \vec v  \|^2 = \langle \vec u + \vec v , \vec u + \vec v  \rangle
$$

Recall the [[inner product|properties of the inner product by definition]]:

By linearity in the 1st slot,

$$
\langle \vec u + \vec v , \vec u + \vec v  \rangle = \langle \vec u , \vec u + \vec v  \rangle + \langle \vec v , \vec u + \vec v  \rangle
$$

By conjugate symmetry,

$$
\langle \vec u , \vec u + \vec v  \rangle + \langle \vec u , \vec u + \vec v  \rangle = \overline{\langle \vec u + \vec v , \vec u  \rangle} + \overline{\langle \vec u + \vec v , \vec v  \rangle}
$$

Again by linearity in the first slot,

$$
\overline{\langle \vec u + \vec v , \vec u  \rangle} + \overline{\langle \vec u + \vec v , \vec v  \rangle}=\overline{\langle \vec u , \vec u  \rangle} + \overline{\langle \vec v , \vec u  \rangle} + \overline{\langle \vec u , \vec v  \rangle} + \overline{\langle \vec v , \vec v  \rangle}
$$

Again by conjugate symmetry,

$$
\overline{\langle \vec u , \vec u  \rangle} + \overline{\langle \vec v , \vec u  \rangle} + \overline{\langle \vec u , \vec v  \rangle} + \overline{\langle \vec v , \vec v  \rangle} = \langle \vec u , \vec u  \rangle + \langle \vec u , \vec v  \rangle + \langle \vec v , \vec u  \rangle + \langle \vec v , \vec v  \rangle
$$

since $u,v\in \vec v ; \vec u \bot \vec v $:

$$
\langle \vec u , \vec v  \rangle=0;\langle \vec v , \vec u  \rangle=0
$$

By definition

$$
\langle \vec u , \vec u  \rangle=\left\| \vec u  \right\|^2;\langle \vec v , \vec v  \rangle=\left\| \vec v  \right\|^2
$$

Hence

$$\| \vec u + \vec v  \|^2 = \| \vec u  \|^2 + \| \vec v  \|^2.$$
{{End hidden}}
```

(End style example(s))

DO NOT COPY CONTENT LITERALLY FROM STYLE EXAMPLE(S) IN YOUR RESPONSE. WRITE ON THE TOPIC BELOW:

## topic prompt
