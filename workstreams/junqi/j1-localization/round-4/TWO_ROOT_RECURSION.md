# M12 · Exact optimization with two external labels

**Scope.** Count the designated original edges alive **after** each
insertion, including an edge on its own insertion. A triangle kills
all originals in it permanently. Work in finite count units, before
division by $n^4$. Let $H$ be the triangle-free original set. Let $C$
have $m$ vertices and $x,y$ be two distinct outside labels. Fix a
complete core order with its $h$ core originals first. In this section
the universe is $C\cup\{x,y\}$.

Write $G_t$ for the core graph after $t$ core insertions and $K_t$ for
its installed originals having no core triangle. For $S=\{x,y\}$, the
state and initial state are
$$
 (t,P_x,P_y,\eta),\qquad(h,\varnothing,\varnothing,0).
$$
Here $P_z\subseteq C$ consists of the installed contacts of $z$ and
$\eta$ records installation of $xy$. Put the core originals first,
preserving their fixed order. This prefix convention is exact for
the unweighted problem. The total contribution of all original steps
is $|H|(|H|+1)/2$ by triangle-freeness, and the subsequent graph and
core order are unchanged. Use this **same** convention before restricting
a larger history for the weighted bounds in [M13](SHARED_WITNESS_DUAL.md).

At a step, install one missing contact, install $xy$ if missing, or
advance one core step. While any originals remain, only original
insertions are permitted. At each **post** state compute the live sets

* Core originals $K_t\setminus W$, where
  $W=K_t\cap([P_x]^2\cup[P_y]^2)$ and $[P]^2$ means unordered pairs in $P$.
* Spokes $xi\in H$ with $i\in P_x$, $N_{G_t}(i)\cap P_x=\varnothing$
  and either $\eta=0$ or $i\notin P_y$. Apply the same formula with
  $x,y$ exchanged.
* The pair $xy$ if original, installed, and $P_x\cap P_y=\varnothing$.

These formulas exhaust the third vertices of a triangle. The union
in $W$ counts a double death once. Let $\mathcal A$ denote the union
of the live sets. For insertion $d$ and tested edge $g$ let
$T=(g\cup d)\cap S$. For each nonempty $T\subseteq S$ fix a nonnegative
weight $w_T$, and for each possible loss slot $(t,g)$ fix a price
$\lambda_{tg}\ge0$. Give this transition reward
$$
 r=\sum_{g\in\mathcal A:\ T\ne\varnothing} w_T
 - {\bf1}_{d\subseteq C}\sum_{g\in W}\lambda_{tg}.
$$
An optional signed transition term for M13 can be added.
Set $F=0$ at the complete graph and elsewhere take the maximum of
$r+F(\text{successor})$ over the indicated steps. The number of states
is at most $(\binom m2+1)2^{2m+1}$. The graph and rewards are determined
by the state and chosen step. Every path expands to a permitted order,
and every prefix-sorted order is such a path. Backward induction on
the number of missing edges proves exactness.

With all weights and prices one, the result equals the largest
**difference** between the full count and the core count for this
fixed induced order, namely $n^4(J-L)$. The common initial core steps
cancel. No future contact can restore a dead original. In particular
a core step cannot change either contact set, and installation of
$xy$ changes the spoke tests on **that same step**. Removing the $y$
coordinate, its spokes and the $xy$ flag recovers the single-root
recursion. For zero outside labels the difference is identically zero.

## Independent finite checks

Run `python3 -B light_checks/pairs.py`. The implementation uses an
installed-edge bit mask and direct triangle tests. A second calculation
assigns ranks $\tau$ to the ordered pairs and sums, for each $ij\in H$,
$$
 \min\bigl(\{\max(\tau_{iv},\tau_{jv}):v\ne i,j\}
             \cup\{1+\max\tau\}\bigr)-\tau_{ij}.
$$
It exhausts the 2,880 allowed orders with prefix lengths on four labels
and compares maxima for all 114 one-root problems and 41 two-root
problems (L27–L28). In a full checkout the optional `--r3` flag
also compares every single-root optimum to the Round III implementation.

L30 takes core order $02,12,01$ and original set $02,12,03,14$.
For $34$ at suffix positions $1,\dots,6$, independent enumeration gives
maxima $16,16,17,16,16,16$ for the difference above. Making $34$ original
gives 17. These are regression checks. The general assertion follows
from the induction.
