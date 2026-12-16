# An edge price using the smaller current degree

## Finite inequality

Let $J$ be a simple graph on $n\ge 1$ vertices, with any set $M$ of
marked edges that lie in no triangle of $J$. Use uniform vertex mass
$1/n$ and unordered edge mass $1/n^2$. Write $\int_M$ for summation
over marks with this edge mass. Put
$$
 T=|E(J)|/n^2,\qquad L=|M|/n^2,\qquad
 y_v=\deg_J(v)/n,\qquad m_v=1-y_v,\qquad \mu=\int m=1-2T .
$$
The omissions include each vertex itself. Define
$$
 z=\min\{1/2,\min_v m_v\},\qquad p=1-z,\qquad
 w_{uv}=\min(y_u,y_v),\qquad F_z(w)=\frac p w+\frac w z-2 .
$$
Every mark $uv$ has disjoint current neighborhoods, so
$y_u+y_v\le1$ and $0<w_{uv}\le1/2$. Also $z>0$ and $y_v\le p$.

**Theorem.** With these conventions,
$$
 \boxed{\displaystyle \mu-z\ \ge\ \int_M F_z(w_{uv}).}          \tag{1}
$$
In particular, the argument of $F_z$ is the actual smaller degree,
including when it is strictly below $z$. No approximation in $n$
is needed. Compared with the [constant price](../e6-next/STATIC.md),
the gain at each mark is explicit. For $r=\sqrt{zp}$ and
$K=2\sqrt{p/z}-2$,
$$
                  F_z(w)=K+\frac{(w-r)^2}{zw}.                   \tag{2}
$$

## Proof by distributing vertex budgets

Each vertex $v$ has budget $b_v=m_v-z=p-y_v$. Let $g_v$ be its
marked degree divided by $n$. A price $c$ on one incidence costs
$c/n$ of that vertex's budget. Thus the sum of both endpoint prices
over edges in units $1/n^2$ is at most $\int b=\mu-z$ if every
vertex respects its budget. All prices below are nonnegative.

For $z=1/2$, every degree is at most $z$. At vertices with $g_v>0$
give each marked incidence price $b_v/g_v$. At the smaller endpoint
of a mark this alone gives
$$
                 \frac{p-w}{w}=F_z(w)+1-w/z\ \ge\ F_z(w)
$$
as a lower bound. This proves (1) even if $\min_v m_v>1/2$, when
there need not be an omission set of mass $z$.

Suppose henceforth that $z<1/2$. Let $C$ be the omitted set of a
vertex with omission $z$, including that vertex. It has mass $z$
and meets every mark, since an edge between two neighbors of the
chosen vertex would be triangular. At $v\in C$ let $d_v$ be the
normalized degree in marks internal to $C$. Use the internal
incidence price
$$
 \kappa(y)=
 \begin{cases}
 0,&y=0,\\
 (p-y)/y,&0<y\le z,\\
 \min\{F_z(y),(p-y)/z\},&z<y\le p .
 \end{cases}                                                     \tag{3}
$$
The two positive-degree formulas agree at $z$. Since
$d_v\le\min(y_v,z)$, we have $d_v\kappa(y_v)\le b_v$.
If $g_v>d_v$, assign the remaining budget equally to crossing
marks at $v$, at price $(b_v-d_v\kappa(y_v))/(g_v-d_v)$.
Outside $C$ use price $b_v/g_v$ whenever $g_v>0$.
Any budget left over at a vertex remains unused.

For $0<y_v\le z$ every marked incidence at $v$ receives at least
$(p-y_v)/y_v$. Inside $C$ this follows for a crossing incidence
because its remaining budget is
$(y_v-d_v)(p-y_v)/y_v$ and $g_v-d_v\le y_v-d_v$.
The other incidences satisfy the bound directly. Thus a mark with
$w\le z$ receives at least $F_z(w)+1-w/z$ at its smaller endpoint.
It remains to check marks with both degrees greater than $z$.

### Internal marks

Order the endpoint degrees as $z<y\le Y\le p$. If
$\kappa(y)=F_z(y)$ this suffices. Otherwise
$$
 F_z(y)-\frac{p-y}{z}
       =\frac{(2y-p)(y-z)}{zy}>0 .
$$
Hence $Y\ge y>p/2$, and both prices equal the second entry in
the minimum in (3). Their sum is at least $(2p-1)/z$ since
$y+Y\le1$. This bounds $F_z(y)$ from above by convexity and
$F_z(z)=F_z(p)=(2p-1)/z$.

### Crossing marks

Let the inner endpoint have degree $y$ and internal marked degree
$d$, and the outer endpoint omission $s$. Disjoint neighborhoods
give $z<y\le s<p$. Write $g$ for the outer marked degree and
$a$ for the inner crossing marked degree, both normalized. All
marked neighbors of the outer endpoint lie in $C$ and avoid the
inner endpoint's internal marked neighbors. Therefore
$$
                  0<g\le z-d,\qquad 0<a\le y-d.
$$
In particular, $d<z$. The two assigned prices sum to at least
$$
             P(s)=\frac{s-z}{z-d}+
                        \frac{p-y-d\kappa(y)}{y-d}.
$$
Direct subtraction gives
$$
 (y-d)(P(y)-F_z(y))
   =d\left(\frac{(y-z)^2}{z(z-d)}+F_z(y)-\kappa(y)\right)\ge0 .  \tag{4}
$$
Since $P$ has slope $1/(z-d)\ge1/z$ and $F_z'(s)\le1/z$,
$P(s)\ge\max(F_z(y),F_z(s))$. This pays the required price when
$y\le1-s$. In the remaining case $1-s<y\le s$ we have $s>1/2$ and
$$
 F_z(s)-F_z(1-s)
       =(2s-1)\left(\frac1z-\frac{p}{s(1-s)}\right)\ge0
$$
because $s\in[z,p]$. This covers the other choice of smaller
endpoint and proves (1).

## Slack kept by the estimate

Let $u_v$ be the unused vertex budget and let $\Delta_e$ be the sum
of the two assigned prices on a mark minus $F_z(w_e)$. We have the
exact identity
$$
 \mu-z-KL=\int u+\int_M\left(\frac{(w_e-r)^2}{zw_e}+\Delta_e\right).
                                                                    \tag{5}
$$
Every term is nonnegative. In particular $\Delta_e\ge 1-w_e/z$
when $w_e\le z$. On the crossing marks considered in (4), put
$b=p-y-d\kappa(y)$. There is a further decomposition
$$
 \begin{aligned}
 \Delta_e={}&
 (s-z)\left(\frac1g-\frac1{z-d}\right)
 +b\left(\frac1a-\frac1{y-d}\right)\\
 &+\frac d{y-d}\left(\frac{(y-z)^2}{z(z-d)}
                          +F_z(y)-\kappa(y)\right)\\
 &+\frac{s-y}{z-d}+F_z(y)-F_z(w_e).
 \end{aligned}                                                     \tag{6}
$$
The first line measures unused degree capacity and the second is
the surplus in (4). The last line as a whole is nonnegative by
the slope and reflection bounds in the proof. Thus (5) separates
the degree penalty from other losses paid by the same budgets.

## Consequence for nested marks on one insertion history

Consider $k$ snapshots on the same labelled vertices with only
edge insertions and $M_1\supseteq\cdots\supseteq M_k$. This holds
from the end of a triangle-free designated prefix onward if $M_i$
consists of its originals still in no triangle. Write $L_{k+1}=0$
and index all snapshot quantities by $i$. For nonnegative weights
$a_i$ set
$$
 A_m=\sum_{i\le m}a_i/z_i,\qquad B_m=\sum_{i\le m}a_i(1-z_i),
 \qquad W_m=\sum_{i\le m}a_i .
$$
Then
$$
 \boxed{\displaystyle
 \sum_{i=1}^k a_i(\mu_i-z_i)
 \ \ge\ 2\sum_{m=1}^k (L_m-L_{m+1})
                    \left(\sqrt{A_m B_m}-W_m\right).}             \tag{7}
$$

Indeed, each mark present through snapshot $m$ and gone thereafter
has nondecreasing smaller degree $w_i$ for $i\le m$. Also $z_i$ is
nonincreasing, so $r_i^2=z_i(1-z_i)$ is nonincreasing. If $A_m>0$,
take expectation with weights $(a_i/z_i)/A_m$ on these indices.
The covariance of $r_i^2$ and $1/w_i$ is nonnegative, as seen by
averaging the product of their differences at two independent
indices and dividing by two. Thus
$$
 \begin{aligned}
 \sum_{i\le m}a_i(F_{z_i}(w_i)+2)
 &=A_m\,\mathbb E(w_i+r_i^2/w_i)\\
 &\ge A_m\,\mathbb E w_i+B_m\,\mathbb E(1/w_i)\\
 &\ge A_m\,\mathbb E w_i+B_m/(\mathbb E w_i)
 \ge 2\sqrt{A_mB_m}.
 \end{aligned}
$$
If $A_m=0$ all these weighted costs vanish. Sum over the actual
marks by their last snapshot and apply (1) to obtain (7). The
price in (7) is sharp for the relaxed optimization over positive
nondecreasing degrees of one mark, since the constant choice
$w_i=\sqrt{B_m/A_m}$ gives equality when $A_m>0$. This makes no
assertion that those degrees can be attained by a graph history.

## A quantitative two-snapshot obstruction

Let two actual snapshots of one insertion chain have respective
times at least $T(2)=.32$ and $T(3)=.39$, where $T(u)$ denotes
the [static parametrization](../e6-next/STATIC.md). Suppose the
marked edges of the second are a subset of the marked edges of
the first. Write their masses as $L_1,L_2$. Then
$$
            L_1\le .08-10^{-6}\quad\text{or}\quad
            L_2\le .03-10^{-6}.                                \tag{8}
$$
Each bare static threshold is approachable at its own time. In the
limit take a clique of mass $u(u-1)/(1+u^2)$ and two independent
sets of masses $u/(1+u^2),1/(1+u^2)$. Join consecutive parts
completely and mark the pairs of the last two parts. The limiting
time is $T(u)$. Finite diagonal corrections vanish. No simultaneous
attainment is assumed.

Indeed fix $u=2$ or 3 and put
$z_*=(1+u^2)^{-1}$, $E=u z_*^2$, $r_*=u z_*$.
Then $E=.08,.03$ and $r_*=.4,.3$, respectively.
As a function of $z$, $K=2\sqrt{(1-z)/z}-2$ has
$$
 K'=-1/(z\sqrt{z(1-z)}),\qquad
 K''=(3-4z)/(2z[z(1-z)]^{3/2})\ge8.
$$
Thus $z+EK(z)$ is minimized at $z_*$, with minimum
$1-2T(u)$. If both proposed losses fail, then $z\ge L>.02$
at each snapshot by the cover, and $K\le12$. From (5),
$$
 4E(z-z_*)^2+\int_M\frac{(w-r)^2}{zw}\le K(E-L)<12\cdot10^{-6}.
$$
It follows that $|r-r_*|\le |z-z_*|/r_*<.034$ using
$E\ge.03$, $r_*\ge.3$. Also $zw\le z/2$ and $zK\le1$.
On the **same** later marks of mass greater than $.02$ the
mean absolute difference between $w$ and $r$ is at most
$\sqrt{10^{-6}/(2\cdot.02)}=.005$ at either snapshot.
Their average smaller degree would drop from above $.361$ to
below $.339$, impossible under insertions. This proves (8).
The main integral proof uses the continuous chain and does not
subtract this two-snapshot loss a second time.
