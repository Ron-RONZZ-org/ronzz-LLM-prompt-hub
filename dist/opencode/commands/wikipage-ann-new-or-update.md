---
description: Wikipage ANN new or update
---

## References

- academic journals/conference papers/preprints/other reputable sources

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

### IMPORTANT: think of reader

- primary reader: non-math-major engineers looking to consolidate their math
- academic register
- concise language
- minimise technical jargons
- focus on core concept and basic applications
- do not try to include everything

### Show, don't tell

- demonstrate with math, not words
  - NO blabla about what readers can see for themselves in the math demonstrations.
  - NO empty metacomments

#### GOOD

```wikitext
== Mathematical definition ==

Let $V$ be a vector space over $\mathbb{F}$.

Map

$$
\begin{aligned}
\langle \cdot, \cdot \rangle : V \times V \to \mathbb{F}\\
\quad (u, v) \mapsto \langle u, v \rangle
\end{aligned}
$$

is an '''inner product''' on $V$ if 4 conditions are satisfied:

* '''Linearity in the 1st slot''': $\forall (u, v, w \in V, a \in \mathbb{F}), \langle u + v, w \rangle = \langle u, w \rangle + \langle v, w \rangle$ and $\langle au, v \rangle = a \langle u, v \rangle$
* '''Definiteness''': $\langle v, v \rangle = 0 \iff v = \vec 0$.
* '''Positivity''': $\forall v \in V, v \neq \vec 0, \langle v, v \rangle > 0$
* '''Conjugate symmetry''': $\forall u, v \in V, \langle u, v \rangle = \overline{\langle v, u \rangle}$.

<blockquote>
Recall:

$$\forall x\in\mathbb{R},\; x=\overline{x}$$

Hence, for real vector spaces, conjugate symmetry of an inner product becomes actual symmetry.
</blockquote>

<blockquote>
'''Warning''': confusingly, the convention in physics is often the exact opposite: an inner product is linear in the second slot and anti-linear in the first slot.
</blockquote>
```
#### BAD

```wikitext
Most laws of nature are stated as rules about how quantities change, so differential equations appear throughout science and engineering: the swinging of a pendulum, the cooling of a hot drink, the growth of a population, and the discharge of a capacitor are all described by differential equations. This article explains what a differential equation is and how equations are classified, then works through the most common exact methods of solution, each illustrated by a concrete numerical example that needs no background knowledge beyond school algebra. It treats '''ordinary differential equations''' (ODEs), in which the unknown function depends on a single independent variable, in the most detail, and gives shorter accounts of '''partial differential equations''' (PDEs) and of the numerical, series, and qualitative methods used when no exact formula exists.
```
(full of useless ramble and metacomments)

### show derivation

- multiplication/division of both sides, algebraic manipulation, etc.

### discuss case-by-case

- do not confound different cases meriting different solution approaches/having different properties together

#### GOOD

- discuss differential equations in general in a page (definition/classification/general solution strategies: algebraic manipulation/numerical solution), then link to separate pages discussing ordinary differential equations and partial differential equations (definitions), which then links to pages discussing first order ordinary differential equation (general form, specific solution methods unique to 1st order ODE), 2nd order ...

### definition > example

- always begin discussion with abstract general-case definitions
- then provide concrete examples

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

### Good examples to imitate

- https://librescience.org/wiki/Ring_(mathematical_concept)
- https://librescience.org/wiki/Vector_space

## Style examples

- $1

## TASK

- $2
