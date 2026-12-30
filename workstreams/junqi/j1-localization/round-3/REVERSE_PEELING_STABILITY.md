# M04 · Slack in reverse order

Use whole-graph units. For a triangle-free prefix, let a deletion list end in
an induced bipartite graph of sides $u\le v$ and total mass $r$.
At a deletion with current size fraction $y$ write $t$ for the degree
to remaining vertices and let $\xi=m(y)y-t\ge0$. Write
$L_n(r)=n^{-1}\sum_{y>r}m(y)y$ on the actual deletion mesh,
$H_C$ for the remaining edge mass and $D_C=uv-H_C$. Then

$$
 \delta=L_n(r)+r^2/4-h
    =D_C+(v-r/2)^2+\frac1n\sum\xi.                       \tag{1}
$$

Each lost original is counted exactly at its earlier endpoint. For the
[staged rule](../refinement/CORE_OPTIMIZATION.md) the upper sum differs
from the integral by at most $4/(11n)$, since the integrand is nondecreasing.
In particular the limiting formula uses the integral. This is the slack
identity also underlying [the admission pass](../refinement/EXTENSION.md).
The following consequences keep its allocation and the ordering of the labels.

For any $\lambda>0$, all but at most
$(\delta-D_C-(v-r/2)^2)/\lambda$ mass of deletions have remaining
degree at least $m(y)y-\lambda$. The core has discrepancy $D_C$
to this specific biclique and at most $D_C+r\sqrt{\delta-D_C}$
to a balanced biclique on the same retained space (fractional cut,
or add $r/n$ for rounding). Indeed moving mass $d$ changes $d(r-d)$
pairs. These conclusions include exact saturation.

**Terminal segment constraint.** Take the last $b$ mass of the list
or simply any sublist
within those last $b$ labels. For a label $z$ in this segment its actual
two core contact masses $x_z,y_z$ satisfy
$$
 x_z+y_z\ge m(y)y-\xi_z-(y-r),\qquad x_z y_z\le D_C .
$$
The last product counts a rectangle forced missing by triangle-freeness.
Put $w=\inf_{r<y\le r+b}(m(y)y-y+r)-\lambda$. If
$w>0$, $w^2>4D_C$, and $w+\sqrt{w^2-4D_C}>v$, every label except
those with $\xi_z>\lambda$ has a unique dominant core side,
with more than $v/2$ neighbors there and at most
$(w-\sqrt{w^2-4D_C})/2$ on the other. This follows by solving the
quadratic at its actual sum, since the lower root decreases with that sum.
Two labels with the same dominant side cannot be adjacent. If each
core vertex has induced degree at least $d$ with
$v-d\le v/2$, there cannot even be a minority contact, since it
would miss more than $v/2$ on the dominant side. In that case the
core and all these good labels induce a single properly colored graph.
The membership rule refers to the original terminal sides throughout.

A further order constraint holds for any terminal interval of mass
$b$ and subset $S$ in that interval of mass $s$. If all its members
have degree to the core at most $T$, then, writing $Z$ for the
mass of edges from $S$ to later deletions outside $S$,
$$
 \frac1n\sum_{z\in S}\xi_z
 \ge \frac1n\sum_{z\in S}m(y_z^{\rm size})y_z^{\rm size}
       -Ts-s^2/4-Z,\qquad Z\le s(b-s).
$$
Here $y_z^{\rm size}$ denotes current size. This is Mantel on $S$,
counting each edge only at its deletion. Disjoint subsets can use
the same inequality together, retaining the actual directed counts
$Z$. For exact saturation no positive right side is possible.
In particular near-saturation restricts where low-contact types can
be placed. We make no randomness claim about the list.

A graphon application can take subsequences with marks for the
terminal colors, the deletion rank and deficiency and contact masses.
Equivalently use each fixed terminal segment and its good labels in
finite approximants and retain the colors by compactness. The
inequalities on norms, masses, star moments and induced edge counts
pass to limits. Use strict slack when thresholding, or keep the
labels rather than thresholding again after passage to the limit.
These are original-graph statements and do not permute the suffix.
