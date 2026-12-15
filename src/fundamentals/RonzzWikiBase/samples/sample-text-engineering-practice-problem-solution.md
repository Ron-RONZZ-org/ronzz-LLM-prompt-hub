```wikitext
== Exercise 1 ==

[[File:beam-2point-loads.svg|thumbnail|500px|center]]
A straight beam $AD$ lies along the axis $(A,\hat{x})$, resting on 2 simple supports at B and D, and carries 2 point loads at A and C. Let $AB=a$, $BC=b$, $CD=c$, with $a+b+c=\mathrm{l}$.

# Identify mechanical actions on the beam. Comment on the staticity of the system;
# Calculate the magnitude and direction of mechanical actions at the supports;
# Determine the internal forces and bending moments and illustrate with diagrams.

Known:

* $\| \vec F_A \|=20\,\pu{kN}$ and $\|\vec F_C \|=40\,\pu{kN}$, both along $-\hat{y}$;
* $a=2.5\,\pu{m}$, $b=3\,\pu{m}$, $c=2\,\pu{m}$.

=== 1.1 Staticity ===

{{Hidden solution}}

[[File:Beam-2point-loads-reaction.svg|thumbnail|500px|center]]

4 external [[mechanical action]]s on the beam:

* 2 known point forces $\vec{F}_A=-20\,\hat{y}$ and $\vec{F}_C=-40\,\hat{y}$, in $\pu{kN}$;
* 2 '''unknown''' reactions $\vec{R}_B=R_B\hat{y}$ and $\vec{R}_D=R_D\hat{y}$ of the simple supports at B and D.

2 '''active constraints''':

$$
\begin{cases}
\sum F_y=0; \\
\sum M_A=0.
\end{cases}
$$

Hence

$$
\mathrm{DOF}=2-2=0
\therefore \text{The system is isostatic.}
$$
{{End hidden}}

=== 1.2 mechanical loads at support ===

{{Hidden solution}}
Equilibrium condition

$$
\begin{cases}
\sum F_y=0: & R_B+R_D=20+40=60\,\pu{kN} \\
\sum M_z(A)=0: & 2.5R_B+7.5R_D-5.5\times40=0
\end{cases}
$$

Solve algebraically,
$$
R_D=14\,\pu{kN},\quad R_B=46\,\pu{kN}.
$$

Both reactions are positive hence directed along $+\hat{y}$.
{{End hidden}}

=== 1.3 Internal forces and bending moments ===

{{Hidden solution}}
Use point $A$ as origin, then each point $P$ on the beam is represented by a unitless parameter $x=\frac{\| AP \|}{\mathrm{m}}$.

No horizontal load acts, so axial force $F_\vec x(x)=0$ throughout the beam.

[[File:Beam-Shear-Force-Bending-Moment-Diagrams.svg|thumbnail|center|500px]]

{| class="wikitable center"
|-
! Segment
! Range
! $F_\vec y(x)$
! $M_\vec z(A)$
|-
| AB
| $0<x<a$
| $-20\,\pu{kN}$
| $-20x\,\pu{kN.m}$
|-
| BC
| $a<x<a+b$
| $+26\,\pu{kN}$
| $-20x+46(x-a)\,\pu{kN.m}$
|-
| CD
| $a+b<x<a+b+c$
| $-14\,\pu{kN}$
| $-20x+46(x-a)-40(x-a-b)\,\pu{kN.m}$
|}

Key ordinates:

{| class="wikitable center"
|-
! Section
! $V$
! $M$
|-
| A
| $0$ to $-20\,\pu{kN}$
| $0$
|-
| B
| $-20$ to $+26\,\pu{kN}$
| $-50\,\pu{kN.m}$
|-
| C
| $+26$ to $-14\,\pu{kN}$
| $+28\,\pu{kN.m}$
|-
| D
| $-14$ to $0\,\pu{kN}$
| $0$
|}
{{End hidden}}
```
