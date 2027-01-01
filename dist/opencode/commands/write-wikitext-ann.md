---
description: write wikitext ANN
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

### English please

- if text not in English, translate into English
- Use British spelling
  - organisation, NOT organization, etc.
- Use oxford commas
  - bread, wine, and apple, not bread, wine and apple

## Style example

```wikitext
[[Category:Artificial neural network]]
'''Backpropagation''' is an algorithm used to train [[artificial neural network (ANN)|ANNs]].

== Definition ==

Let $L$ represent the number of layers in the [[artificial neural network (ANN)]], $\vec a^{(0)}$ be the input value.

Let $\mathbf{W}^{(l)}, \vec b^{(l)}$ represents [[artificial neuron|'''weights''' and '''biases''']], $\vec z^{(l)}=\mathbf{W}^{(l)}\vec a^{(l-1)}+\vec b^{(l)}, \vec a^{(l)}=\sigma(\vec z^{(l)})$ pre-activation and activation of layer $l=1,\dots,L$, where $\sigma$ is the [[activation function]].

For a single training example $(\vec x,\vec y)$, where $\vec x,\vec y$ are input/expected output respectively, by definition

$$
\vec a^{(0)}=\vec x.
$$

=== Sensitivity ===

Define '''sensitivity''' at layer $l$:

$$
\delta_j^{(l)}=\frac{\partial C}{\partial z_j^{(l)}}
$$

In vector form:

$$
\vec{\delta}^{(l)}
=
\nabla_{\vec a^{(l)}}C\odot \dot \sigma (\vec z^{(L)}),
$$

<div class="mw-collapsible mw-collapsed hidden" data-expandtext="Show proof" data-collapsetext="Hide Proof"><br>
By the [[chain rule of differentiation]],

$$
\delta_j^{(l)}
= \sum_k
\frac{\partial C}{\partial a_k^{(L)}}
\frac{\partial a_k^{(L)}}{\partial z_j^{(L)}}.
$$
</div>

<blockquote>
In some textbook, $\delta_j^{(l)}$ is referred to as '''error'''. We discourage this use, as $\delta_j^{(l)}$ is a local gradient, not an "error" in its ususal sense, and calling it an error can lead to serious confusion.
</blockquote>

==== Sensitivity of the output layer ====

By [[#Sensitivity|definition of sensitivity]],

$$
\vec{\delta}^{(L)}=\nabla_{\vec a^{(L)}}C\odot\sigma'(\vec z^{(L)}).
$$

==== Sensitivity of previous layers ====

$$
\vec{\delta}^{(l)}
=
\left(
\left(\mathbf{W}^{(l+1)}\right)^T
\vec{\delta}^{(l+1)}
\right)
\odot
\sigma^{\prime}\left(\vec z^{(l)}\right),
\qquad l=L-1,\dots,1.
$$

<div class="mw-collapsible mw-collapsed hidden" data-expandtext="Show proof" data-collapsetext="Hide Proof"><br>
By definition of an [[artificial neuron]],
$$
z_k^{(l+1)}=\sum_j W_{kj}^{(l+1)}a_j^{(l)}+b_k^{(l+1)},
\qquad
a_j^{(l)}=\sigma\left(z_j^{(l)}\right).
$$

Hence by the chain rule,

$$
\begin{aligned}
\delta_j^{(l)}
&=\frac{\partial C}{\partial z_j^{(l)}}\\
&=\sum_k
\frac{\partial C}{\partial z_k^{(l+1)}}
\frac{\partial z_k^{(l+1)}}{\partial a_j^{(l)}}
\frac{\partial a_j^{(l)}}{\partial z_j^{(l)}}\\
&=\sum_k
\delta_k^{(l+1)}
W_{kj}^{(l+1)}
\sigma^{\prime}\left(z_j^{(l)}\right).
\end{aligned}
$$

In matrix form,

$$
\vec{\delta}^{(l)}
=
\left(
\left(\mathbf{W}^{(l+1)}\right)^T
\vec{\delta}^{(l+1)}
\right)
\odot
\sigma^{\prime}\left(\vec z^{(l)}\right),
\qquad l=L-1,\dots,1.
$$
</div>

=== Local gradients ===

==== Biases ====

$$
\nabla_{\vec b^{(l)}}C=\vec{\delta}^{(l)}.
$$

<div class="mw-collapsible mw-collapsed hidden" data-expandtext="Show proof" data-collapsetext="Hide Proof"><br>
$$
\delta_k^{(l)}=\frac{\partial C}{\partial z_k^{(l)}} \text{ (by definition)}\\
\frac{\partial z_k^{(l)}}{\partial b_j^{(l)}}=
\begin{cases}
1, & k=j,\\
0, & k\neq j.
\end{cases}
$$

By the [[chain rule of differentiation]],

$$
\frac{\partial C}{\partial b_j^{(l)}}
=
\sum_{k=0}^{n_l-1}
\frac{\partial C}{\partial z_k^{(l)}}
\frac{\partial z_k^{(l)}}{\partial b_j^{(l)}}
=
\delta_j^{(l)}.
$$

In vector form,

$$
\nabla_{\vec b^{(l)}}C=\vec{\delta}^{(l)}.
$$
</div>

==== Weights ====

$$
\nabla_{\mathbf{W}^{(l)}}C
=
\vec{\delta}^{(l)}
\left(\vec a^{(l-1)}\right)^T,
$$

<div class="mw-collapsible mw-collapsed hidden" data-expandtext="Show proof" data-collapsetext="Hide Proof"><br>
$$
\frac{\partial z_k^{(l)}}{\partial W_{ij}^{(l)}}=
\begin{cases}
a_j^{(l-1)}, & k=i,\\
0, & k\neq i.
\end{cases}
$$

By the [[chain rule of differentiation]],

$$
\frac{\partial C}{\partial W_{ij}^{(l)}}
=
\sum_{k=0}^{n_l-1}
\frac{\partial C}{\partial z_k^{(l)}}
\frac{\partial z_k^{(l)}}{\partial W_{ij}^{(l)}}
=
\delta_i^{(l)}a_j^{(l-1)}.
$$

In matrix form,

$$
\nabla_{\mathbf{W}^{(l)}}C
=
\vec{\delta}^{(l)}
\left(\vec a^{(l-1)}\right)^T,
$$
</div>

== Training ==

From [[#Definition]],

$$
\begin{cases}
\nabla_{\vec b^{(l)}}C=\vec{\delta}^{(l)},\\
\nabla_{\mathbf{W}^{(l)}}C=\vec{\delta}^{(l)}\left(\vec a^{(l-1)}\right)^T.
\end{cases}
$$

With training dataset $S$ and sample batch $B \in S$,

$$
\begin{cases}
\mathbf{W}^{(l)}\leftarrow\mathbf{W}^{(l)}-\frac{\eta}{m}\sum_{x\in B}\nabla_{\mathbf{W}^{(l)}}C_x,\\
\vec b^{(l)}\leftarrow\vec b^{(l)}-\frac{\eta}{m}\sum_{x\in B}\nabla_{\vec b^{(l)}}C_x.
\end{cases}
$$

== Python [[pseudocode]] ==

=== Backpropagation ===

<syntaxhighlight lang="python" copy>
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def sigmoid_prime(z):
    s = sigmoid(z)
    return s * (1.0 - s)

def feedforward(self, a):
    """Feedforward input vector a to a_1."""
    for b, w in zip(self.biases, self.weights):
        a = sigmoid(np.dot(w, a) + b)   # note: overwrite a each layer
    return a

def backprop(self, x, y):
    """Return (nabla_b, nabla_w) for a single training example (x, y)."""
    # --- forward pass (recompute zs and activations, since feedforward
    #     only returns the final a_1) ---
    activation = x
    activations = [x]
    zs = []

    for b, w in zip(self.biases, self.weights):
        z = np.dot(w, activation) + b
        zs.append(z)
        activation = sigmoid(z)
        activations.append(activation)

    # --- output layer error (quadratic cost: dC/da = a - y) ---
    delta = (activations[-1] - y) * sigmoid_prime(zs[-1])

    nabla_b = [np.zeros(b.shape) for b in self.biases]
    nabla_w = [np.zeros(w.shape) for w in self.weights]

    nabla_b[-1] = delta
    nabla_w[-1] = np.dot(delta, activations[-2].T)

    # --- backpropagate through hidden layers ---
    num_layers = len(self.weights) + 1
    for l in range(2, num_layers):
        z = zs[-l]
        sp = sigmoid_prime(z)
        delta = np.dot(self.weights[-l + 1].T, delta) * sp
        nabla_b[-l] = delta
        nabla_w[-l] = np.dot(delta, activations[-l - 1].T)

    return nabla_b, nabla_w
</syntaxhighlight>

=== Training ===

<syntaxhighlight lang="python" copy>
import random

def update_mini_batch(self, batch, eta):
    """One SGD step on mini-batch B: sum per-sample gradients, apply W -= (eta/m) * sum."""
    nabla_b = [np.zeros(b.shape) for b in self.biases]
    nabla_w = [np.zeros(w.shape) for w in self.weights]

    m = len(batch)                       # m = |B|  (use actual size; last batch may be short)
    for x, y in batch:
        d_nabla_b, d_nabla_w = self.backprop(x, y)   # = (delta^(l), delta^(l) a^(l-1)^T)
        nabla_b = [nb + dnb for nb, dnb in zip(nabla_b, d_nabla_b)]
        nabla_w = [nw + dnw for nw, dnw in zip(nabla_w, d_nabla_w)]

    # W^(l) <- W^(l) - (eta/m) * sum_{x in B} grad_W C_x
    # b^(l) <- b^(l) - (eta/m) * sum_{x in B} grad_b C_x
    self.weights = [w - (eta / m) * nw for w, nw in zip(self.weights, nabla_w)]
    self.biases  = [b - (eta / m) * nb for b, nb in zip(self.biases,  nabla_b)]

def train(self, training_data, epochs, mini_batch_size, eta, test_data=None):
    """training_data: iterable of (x, y) examples."""
    training_data = list(training_data)
    n = len(training_data)

    for epoch in range(epochs):
        random.shuffle(training_data)
        mini_batches = [
            training_data[k:k + mini_batch_size]
            for k in range(0, n, mini_batch_size)
        ]
        for batch in mini_batches:
            self.update_mini_batch(batch, eta)

        if test_data is not None:
            n_test = len(test_data)
            n_correct = sum(
                int(np.argmax(self.feedforward(x)) == np.argmax(y))
                for x, y in test_data
            )
            print(f"Epoch {epoch}: {n_correct}/{n_test}")
        else:
            print(f"Epoch {epoch} complete")
</syntaxhighlight>
```

(End style example(s))

DO NOT COPY CONTENT LITERALLY FROM STYLE EXAMPLE(S) IN YOUR RESPONSE. WRITE ON THE TOPIC BELOW:

## TOPIC
