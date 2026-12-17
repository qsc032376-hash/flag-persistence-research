# H9 · Degree-weighted adjacent pivots and a linear repair estimate

Use a symmetric triangle-free kernel $W$, degree $f$, unordered edge
mass $h>0$, $Q=\int f^2$, $V=Q-4h^2$, $i=h-Kf$ and
$R=\int i(h-i)=R_1$ as in [moments](../residual/moments/README.md).
Here $K$ is the adjacency operator. Write $\Delta$ for the infimum
of unordered edit to **any** complete biclique plus isolates on an
atomless extension. This differs from $s$, the prescribed spanning
edit. We build on [Junrui's Theorem U at 3301f53](https://github.com/qsc032376-hash/flag-persistence-research/blob/3301f535765d305e2ed157dbdd818275e0af1195/workstreams/junrui/v2/c65d0014fec2134c8070/EDGE_REPAIR.md),
which uses uniformly weighted edge anchors and gives
$\Delta\le(3/2)\sqrt{R/h}$ for finite weighted templates.

**Theorem.** Define
$$
 Z=\int W(u,v)\min(f(u),f(v))\,du\,dv .
$$
Then
$$
 Z\ge Q-\sqrt{QV}\ge h(1-\sqrt{1-4h})>0,\qquad
 \boxed{\quad\Delta\le 3R/Z.\quad}                              \tag{1}
$$
This estimate is linear in $R$ at fixed positive density.
For every completion, with $\epsilon=R/Z$,
$$
 B_*-q\ge (s-3\epsilon)_+^2/50-\epsilon-\sqrt{\epsilon/2}.       \tag{2}
$$
Here $q$ is a limiting score, or use $q=q_n-1/(8n^2)$ in a
finite simple graph. Thus for any $0<\rho\le s$,
$$
 R\le Z\rho^4/2500\quad\Longrightarrow\quad
 B_*-q\ge .0058\rho^2.                                         \tag{3}
$$
These statements do not require J2, a maximizing hypothesis,
or any fixed number of types.

## The two-pivot law

Integrals over anchors use the **ordered** measure $W(u,v)\,du\,dv$
of mass $2h$. Put $m=\min(f(u),f(v))$, $M=\max(f(u),f(v))$.
Both are positive almost surely in this measure. The integrals of
$m,M$ are $Z,2Q-Z$. Those of $1/m,1/M$ sum to
$2\Pr(f>0)\le2$. Cauchy gives
$$
 4h^2\left(\frac1Z+\frac1{2Q-Z}\right)\le2 .
$$
Solving yields the first bound. Rationalize
$Q-\sqrt{QV}=4h^2/(1+\sqrt{1-4h^2/Q})$ and use $Q\le h$ for
the second. In particular one can also use $Z\ge 2h^2/(1-h)$
by $1/M\ge1$ and Cauchy on $m$ alone.

For each anchor let $A=N(v),B=N(u)$ and $C$ the remainder.
For a fractional kernel these are subsets of a common extension:
at a point $(x,t_1,t_2)$ use $t_1<W(v,x)$ for $A$ and
$t_2<W(u,x)$ for $B$, with two independent uniform coordinates.
The kernel on the extension is unchanged. For almost every anchor
the supports are disjoint by triangle-freeness, and each is
independent. In the binary case no extension is needed. More
generally the common-neighbor kernel $K^2(u,v)$ vanishes on
these anchors; averaging it over **all** ordered pairs gives $Q$.

Write $D$ for the holes of $A\times B$, $a_1,b_1$ for original
masses on $A\times C,B\times C$, and $T$ for unordered mass
in $C$. Then the actual same-part masses and off-rectangle mass are
$$
 i(u)=a_1+T,\quad i(v)=b_1+T,\quad
 \mu=a_1+b_1+T,\quad D=f(u)f(v)-h+\mu.
$$
In particular $D$ and $\mu$ belong to one template for each edge.
For the original pivot at $u$, the missing mass across its cut
is $D+f(u)|C|-b_1$, and similarly at $v$. This keeps the degree,
internal and missing variables coupled.

Use $\int_e$ for integration in the ordered anchor measure. Then
$\int_e f(v)i(u)=R$. Also
$$
                     \int_e f(v)D=\int_e f(v)a_1.                \tag{4}
$$
Indeed the left integrand over four vertices is
$W_{uv}f(v)W_{vx}W_{uy}(1-W_{xy})$. Exchanging $u,x$ gives
$W_{uv}f(v)W_{vx}W_{xy}(1-W_{uy})$.
The last factor may be replaced by $1-W_{uy}-W_{vy}$ since
$W_{vx}W_{xy}W_{vy}=0$ almost everywhere. This is precisely the
right side. Integrals over equal-block finite kernels include
repeated labels and the same identity holds with zero diagonal.
It follows that
$$
 \int_e mD\le R,\qquad
 \int_e m\mu\le \int_e[f(v)i(u)+f(u)i(v)]\le2R .               \tag{5}
$$
This uses both directions, and a term for $T$ may be dropped.
Normalize by $Z$, then minimize to obtain (1). If $h=0$ the
graph is empty, $R=\Delta=0$ and no normalization is made.

## Converting to a lifetime test

Apply [perturbation (13)](../residual/isolates/STABILITY.md) to each
actual partition, without rearranging the original or optimizing a
second history for the residual. The finite self allowance there
is at most $1/(8n^2)$. For the graphon case use the same lemma on
the above atomless extension. Average under $m/Z$ relative to
the ordered edge measure. The function $(s-x)_+^2$ is convex,
$\sqrt x$ concave, and $|A||B|\le1/4$. Thus (5) gives exactly
(2), dropping the favorable square. Substitution of
$\epsilon\le\rho^4/2500$ and $\rho\le1/4$ gives (3) by the
[scalar check](repair.py). A complete $.48,.50$ biclique with
$.02$ isolates has $R=0$ and positive edit. Small positive
perturbations with $R>0$ also qualify by continuity of $R,s$
and the positive lower bound for $Z$.

In the other direction a certified $\Delta\ge d$ gives the
additional lower bound $P_J\ge A_0 Z d/3$ in [comparison (9)](../residual/moments/README.md).
Take the **maximum** with prior floors on $P_J$. At fixed
$s\ge\rho$ either (3) holds or $P_J>A_0 Z\rho^4/2500$.
There is no sum of the two outcomes. The [example log](repair.log)
gives $3R/Z=171428947/1470000000$ for the two-density example.
This repair test alone does not exclude that example, which H3
and H5 handle independently. The finite regressions cover all
388 labelled triangle-free graphs on five vertices with uniform
and unequal weights. The proof uses (4), not this enumeration.

**Comparison.** For $h>4/25$ and $R>0$ the bound on edit is
strictly smaller than $(3/2)\sqrt{R/h}$. Indeed
$R\le h^2/4$ pointwise after integration, and (1) gives
$Z>h\sqrt h$ since $1-\sqrt{1-4h}>\sqrt h$ in this range
(square after transposing). Thus $Z^2>4hR$, as required.
