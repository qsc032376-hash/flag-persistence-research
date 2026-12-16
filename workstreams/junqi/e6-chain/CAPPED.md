# A price for marks with a degree cap

Consider the setting of [the smaller-degree price](EDGE_PRICE.md).
A graph $J$ has some of its nontriangular edges marked. Use uniform
vertex mass $1/n$ and unordered edge mass $1/n^2$. Write $M$ for the
marks, $g_v$ for normalized marked degree, $y_v$ for current degree,
$m_v=1-y_v$, and $\mu=\int m$. Put
$$
 z=\min(1/2,\min_v m_v),\qquad p=1-z,\qquad
 w_{uv}=\min(y_u,y_v).
$$
Suppose $g_v\le P$ for every vertex, where $0<P\le1/2$. In the
application $P$ can be a cap on the maximum original degree. It
places no additional constraint on degrees reached by insertions.

## Finite inequality

For $0<w\le1/2$ define
$$
 \begin{aligned}
 G_z(w)&=\frac{p-w}{\min(w,P)}+\frac{w-z}{z},\\
 G^*_z(w)&=\frac{p-w}{\min(w,P)}+\frac{(w-z)_+}{\min(z,P)} .
 \end{aligned}
$$
Then
$$
 \boxed{\displaystyle
 \mu-z\ \ge\ \int_M G^*_z(w_{uv})\ \ge\ \int_M G_z(w_{uv}).}      \tag{1}
$$
The second comparison holds termwise. In particular, for
$F_z(w)=p/w+w/z-2$,
$$
 G_z(w)-F_z(w)=\frac{(p-w)(w-P)_+}{Pw}.
$$
Below $z$, $G^*_z$ keeps the additional $1-w/z$.
When $z>P$ and $w\ge z$, $G^*_z(w)=(1-2z)/P$.

### Budgets

Give vertex $v$ budget $b_v=p-y_v\ge0$. A price on one incidence
uses that price divided by $n$ of the vertex budget. The combined
prices on marks integrate to at most $\int b=\mu-z$ provided no
budget is exceeded. On every mark $y_u+y_v\le1$, so $0<w_{uv}\le1/2$.

For **$z>P$**, at every vertex with $g_v>0$ pay $b_v/g_v$ on each
marked incidence. When $w\le z$ the smaller endpoint pays at least
$(p-w)/\min(w,P)$. When $w>z$ the two endpoints together pay at least
$(2p-1)/P$. These are precisely the required lower bounds. The same
rule handles $z=P=1/2$ since then $w\le z$.

Now suppose **$z\le P$ and $z<1/2$**. The omitted set $C$ of a
vertex with omission $z$, including that vertex itself, has mass $z$
and meets every mark. Otherwise a mark between two neighbors would
be triangular. At vertices outside $C$ with $g_v>0$ keep the price
$b_v/g_v$. At a vertex in $C$ of degree $y$ let $d$ be its normalized
degree in marks internal to $C$. Extend the formula for $G_z$ to
$0<y\le p$. Give each internal marked incidence the price
$$
 \kappa(y)=
 \begin{cases}
 0,&y=0,\\
 (p-y)/y,&0<y\le z,\\
 \min(G_z(y),(p-y)/z),&z<y\le p.
 \end{cases}
$$
All prices are nonnegative, and $d\kappa(y)\le p-y$ since
$d\le\min(y,z)$. Divide any remaining budget among the crossing
marked incidences at this vertex if there are any.

For $0<y\le z$, every incidence at the vertex receives at least
$(p-y)/y$. Indeed a vertex in $C$ retains $(y-d)(p-y)/y$ for
crossings and has crossing marked degree at most $y-d$. Thus
$w\le z$ is handled by the smaller endpoint alone. It remains to
check marks with both endpoint degrees greater than $z$.

### Internal marks

For $z\le y\le p$, $G_z(y)\le(2p-1)/z$. To see this, observe that
$G_z$ is convex there, with both endpoint values equal to
$(2p-1)/z$. It coincides with $F_z$ up to $P$ and continues with
slope $1/z-1/P$, at least the left derivative $1/z-p/P^2$.

Consider degrees $z<y\le Y\le p$ on an internal mark. If
$\kappa(y)=G_z(y)$ the lower bound follows immediately. Otherwise
$G_z(y)>(p-y)/z$, and then $G_z(Y)>(p-Y)/z$ as well. Indeed, for
$z<y\le P$ the difference is $(2y-p)(y-z)/(zy)$, so once strictly
positive it stays positive up to $P$. Beyond $P$ the difference
increases with slope $2/z-1/P>0$. Thus both vertices pay the
second entry of the minimum and together pay at least
$(2p-1)/z\ge G_z(y)=G^*_z(y)$.

### Crossing marks

Let $y$ be the degree at the inner endpoint and $s$ the omission at
the outer one. Thus $z<y\le s<p$. Set $D=\min(y,P)$. The normalized
marked crossing degree at the inner endpoint is at most $D-d$.
At the outer endpoint it is at most $z-d$ because its marked neighbors
lie in $C$ and avoid the marked neighbors of the inner endpoint.
Both denominators are positive. Consequently the sum of the prices
is at least
$$
 Q(s)=\frac{s-z}{z-d}+\frac{p-y-d\kappa(y)}{D-d}.
$$
Direct subtraction gives
$$
 (D-d)\{Q(y)-G_z(y)\}=
 d\left\{\frac{(y-z)(D-z)}{z(z-d)}+G_z(y)-\kappa(y)\right\}\ge0 .
$$
Since $Q$ is increasing, this pays the required price when $w=y$.
If $w=1-s<y$ and $w\ge P$, then $G_z(y)\ge G_z(w)$ by the
nonnegative slope on $[P,p]$. In the remaining case $w=1-s<y$
and $w<P$, we have $s>1/2$. As $Q$ has slope at least $1/z$,
$F'_z\le1/z$, and $Q(y)\ge G_z(y)\ge F_z(y)$,
$$
 Q(s)\ge F_z(s)\ge F_z(1-s)=G_z(w).
$$
The middle comparison follows by subtraction, giving
$(2s-1)(1/z-p/[s(1-s)])\ge0$ because $s\in[z,p]$.
This proves (1) for every mark.

## A common degree for each lifetime in a weighted lower bound

Take any finite list of snapshots of one insertion history, with
nested marks $M_1\supseteq\cdots\supseteq M_k$ and the same cap $P$.
Write $L_i$ for their masses and $L_{k+1}=0$. For nonnegative weights
$a_i$, either choice $H_z=G^*_z$ or $H_z=G_z$ yields
$$
 \boxed{\displaystyle
 \sum_{i=1}^k a_i(\mu_i-z_i)
 \ \ge\ \sum_{m=1}^k(L_m-L_{m+1})
        \inf_{0<w\le1/2}\sum_{i=1}^m a_i H_{z_i}(w).}            \tag{2}
$$

Indeed $w\mapsto z H_z(w)$ is convex. Its left derivative at
fixed $w$ is nondecreasing as $z$ decreases. For $G_z$ the derivatives
on $w\le P$ and $w>P$ are $1-zp/w^2$ and $1-z/P$, respectively.
For $G^*_z$ the left derivative is
$$
 \begin{cases}
  -zp/w^2+\mathbf{1}_{z<w}, & w\le P,\\
  (1-z/P)_+, & w>P,\ z<w,\\
  -z/P, & w>P,\ z\ge w .
 \end{cases}
$$
These formulas are nondecreasing both in $w$ at fixed $z$ and in
chronological order at fixed $w$, since $z_i$ is nonincreasing and
$z(1-z)$ increases on $(0,1/2]$.

For a mark surviving through snapshot $m$, its actual smaller degrees
$w_i$ are nondecreasing up to $m$. Use the weighted mean $\bar w$
with weights $a_i/z_i$ on these indices, ignoring a zero total
weight. Apply the supporting line of $z_iH_{z_i}$ at $\bar w$
using its left derivative $d_i$. The sum of the linear terms
$\sum_{i\le m}(a_i/z_i)d_i(w_i-\bar w)$ is nonnegative by the
weighted covariance inequality for the two nondecreasing lists
$d_i,w_i$. This inequality follows by averaging
$(d_i-d_j)(w_i-w_j)\ge0$ over two independent weighted indices.
Thus the weighted price of this mark is at least
$\sum_{i\le m}a_iH_{z_i}(\bar w)$, giving (2) by summing over the
actual marks and using (1). The common argument in the infimum is
a lower bound on cost. It does not assert that a degree profile can
be realized or that labels can be exchanged between snapshots.

For $G_z$ the infimum is elementary. Put $A=\sum_{i\le m}a_i/z_i$,
$B=\sum_{i\le m}a_i(1-z_i)$ and $W=\sum_{i\le m}a_i$. For $A>0$
the expression on $(0,P]$ has minimum $Ax+B/x-2W$ at
$x=\min(P,\sqrt{B/A})$. On $[P,1/2]$ it equals
$(A-W/P)w+B/P-W$, so it suffices to include its value at $1/2$
in the comparison. If $A=0$ the bound is zero.
