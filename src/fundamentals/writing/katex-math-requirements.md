### Katex math requirements

- Use $...$/$$...$$ delimiters
 - $$ should occupy its own line
- Avoid using $'$ for for particular values of a variable to avoid ambiguity
  - e.g, use $t_1$, $t_2$... not $t'$ for particular $t$ values
  - Nevertheless conventional and to be used: Chemical symbols (e.g, $\mathrm{Pol},\mathrm{Pol}',\mathrm{R},\mathrm{R}'$ when there are multiple polymers and organic groups)
- Use $\dot{}$, $\ddot{}$, ... for derivatives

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

- Use $\vec u$ for vectors and $\mathbf{M}$ for matrices, not simply $u$ or $M$ for clarity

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
```

BAD:
```
There exists $a$ in $B$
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

- Use proper symbols and formatting for chemical equations (\mathrm{})

Generic polymers: $\mathrm{Pol},\mathrm{Pol}',\mathrm{Pol}''$...
Generic organic group: $\mathrm{R},\mathrm{R}',\mathrm{R}''$...
reversible reaction: $\rightleftharpoons$

- Always state reaction conditions, when known

GOOD:
```
$$
\mathrm{Pol{-}COOH}+\mathrm{HOOC{-}Pol}'+\mathrm{ZnO}\xrightarrow[\substack{\text{ionic, exchangeable}\\ \text{moisture-sensitive, acid-labile}}]{\text{150 }^{\circ}\mathrm{C}}\mathrm{Pol{-}COO{-}Zn{-}OOC{-}Pol}'+\mathrm{H_2O}

\mathrm{Pol{-}COOH}+\mathrm{HOOC{-}Pol}'+\mathrm{MO}\overset{\text{150 }^{\circ}\mathrm{C}}{\underset{\substack{\text{ionic, exchangeable}\\ \text{moisture-sensitive, acid-labile}}}{\rightleftharpoons}}\mathrm{Pol{-}COO{-}M{-}OOC{-}Pol}'+\mathrm{H_2O}
$$
```
- Do not use comma ($,\, $) before brackets

GOOD:
```
\mathrm{Pol^{\bullet}} \longrightarrow \mathrm{Pol^{=}} + \mathrm{Pol'^{\bullet}} \text{ (scission)}
```

BAD:
```
\mathrm{Pol^{\bullet}} \longrightarrow \mathrm{Pol^{=}} + \mathrm{Pol'^{\bullet}},\, \text{(scission)}
```
