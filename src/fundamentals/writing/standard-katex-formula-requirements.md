- Formula then terms in a centered wikitable (Capitalise first letter of each term: "Proton", not "proton")
  - call $G$ the "Gravitational constant", not "Newtonian gravitational constant"
  - list variables in their base form: (e.g., when $p^2$ appears in the equation, don't list $p^2$ as "squared momentum", but $p$ as momentum.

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

- Wikitable is for disambiguation: do not list the obvious where no ambiguity can arise.

GOOD:
```wikitext
$$
\ce{Pol-COOH + HOOC-Pol' + MO ->[150 ^\circ C][\substack{ionic, exchangeable\\ moisture-sensitive, acid-labile}] Pol-COO-M-OOC-Pol' + H2O}
$$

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
$$
\ce{Pol-COOH + HOOC-Pol' + ZnO ->[150 ^\circ C][\substack{ionic, exchangeable\\ moisture-sensitive, acid-labile}] Pol-COO-Zn-OOC-Pol' + H2O}
$$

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
(Temperature, water, reaction conditions, ZnO... are unambiguously and obviously what they are. No need to state.)
