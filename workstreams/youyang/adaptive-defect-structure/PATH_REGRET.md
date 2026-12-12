# Certified regret of degenerate chronology paths

**PROVED — COMPUTER-ASSISTED (exact integers), with an independent C++ replay.**

The internal insertions of any chronology trace a monotone path from $(0,0)$ to $(a,b)$. Write $x=\sqrt{2e_A}$ and $y=\sqrt{2e_B}$. The biclique part of the score is
$$\Phi(\text{path})=\int(a-x)(b-y)\,(x\,dx+y\,dy),\qquad \sup\Phi=F(a)-a^2b^2/2 .$$

## Lemma R1 (sound lattice upper bound)

Cut $[0,a]\times[0,b]$ into $N^2$ cells $C(i,j)$ with corners $x_i=ia/N$ and $y_j=jb/N$. A monotone path meets a monotone chain of cells.

All of its $x$-progress inside column $i$ amounts to $(x_{i+1}^2-x_i^2)/2$ units of time. It occurs in rows at or above the row $r(i)$ in which the path enters column $i$. There the integrand is at most $W(i,r(i))=(a-x_i)(b-y_{r(i)})$. The same holds for rows.

Therefore $\Phi\le$ the value of the cell chain under this rule:

- entering a cell from the left earns $W\cdot$ its column's $x$-time;
- entering from below earns $W\cdot$ its row's $y$-time;
- the first cell earns both.

A dynamic program over cell chains maximises this value. If the path must meet a set $R$, restrict to chains that meet a cell intersecting $R$. The result is an upper bound on $\sup\{\Phi:\text{path meets }R\}$. A lower bound on $\sup\Phi$ is the exact value of the best grid staircase, using polynomial integrals.

## Lemma R2 (uniform in the aspect)

Rescale to $s=x/a$ and $t=y/b$. Then $\Phi_a=ab\,(a^2I_1+b^2I_2)$, where
$$I_1=\int(1-s)(1-t)s\,ds,\qquad I_2=\int(1-s)(1-t)t\,dt .$$
The degenerate sets have fixed relative thresholds:
$$\mathrm{DEG}_A=\{s\ge 49/50,\ t\le 3/5\},\qquad \mathrm{DEG}_B=\{t\ge49/50,\ s\le1/2\}.$$

Write $h_X(w)=\sup\{w\cdot(I_1,I_2)\}$ over paths meeting $\mathrm{DEG}_X$. This support function is convex and positively homogeneous. Take $a\in[a_0,a_1]$. The direction $w(a)=(a^2,b^2)$ is a non-negative combination $\alpha w(a_0)+\beta w(a_1)$ with $\alpha+\beta\ge(a_0/a_1)^2$.

Fix one path $p$, the best staircase for the midpoint direction. Then
$$\sup\Phi_a-\sup_{\rm DEG}\Phi_a\ \ge\ ab\big[\alpha(w_0\!\cdot p-U(w_0))+\beta(w_1\!\cdot p-U(w_1))\big]\ \ge\ ab\,(a_0/a_1)^2\,m_{\min},$$
where $U$ is the R1 bound and $m_{\min}$ is the smallest of the four endpoint margins.

## Certificate

`theorem_m_certificate.py` uses $N=300$ and integer arithmetic at scale $6N^4Q^2$. It covers $[0.42,0.45]$ in six subintervals of width $0.005$. Every margin is positive.

| $a$ interval | $m_{\min}$ (scaled) | $c_0\ge$ |
|---|---|---|
| [0.420, 0.425] | 8 201 117 168 000 | 4.01e-5 |
| [0.425, 0.430] | 10 629 641 975 625 | 5.22e-5 |
| [0.430, 0.435] | 13 338 606 367 600 | 6.57e-5 |
| [0.435, 0.440] | 16 155 604 684 000 | 7.98e-5 |
| [0.440, 0.445] | 19 182 319 804 800 | 9.51e-5 |
| [0.445, 0.450] | 22 443 574 332 875 | 1.12e-4 |

`regret_replay.cpp` is an independent implementation using `__int128`, written from the definitions above rather than translated. It reproduces all six margins digit for digit (`replay.log`).

## Scope

The regret is small: degenerate endings cost little because $(a-x)(b-y)$ is small near the corner. That is why the cap in Theorem M is $10^{-4}$ rather than macroscopic. The DP bound itself is valid for any $N$. Larger $N$ only sharpens $c_0$.
