# H3 · Exclusion in cut distance, allowing binary holes and arbitrary orders

In this packet use unordered edge mass, degree in vertex units and
post-insertion score $q_n$ divided by $n^4$, as in the
[residual ledger](../residual/README.md). Write $B=B_*$,
$B_-=.04372729422144104836<B<B_+=.04372729422144104837$
by the [biclique certificate](../../e6-final/BENCHMARK.md).
Use the cut norm $\sup_{S,T}|\int_{S\times T}U|$ in ordered units.

**Theorem.** Let $W_0$ be bipartite on $A,B'$ of sizes $a,b$,
$a+b=1$, with $0<c\le W_0\le d\le1$ across the cut. Put $z=ab$,
$H=\int_{A\times B'}W_0$. If the triangle-free original is within
cut distance $\epsilon$ of $W_0$, then for every $r>0$
$$
 q\le U=\frac{z^2}2-\frac{(z-H-\epsilon)_+^2}2+\frac\epsilon2
 +r(H+\epsilon)+d\left[F(\min(a,b))-\frac{z^2}2\right]
 +(1/2-z)\left(\epsilon+\frac{\epsilon}{cr}\right).              \tag{1}
$$
Use $q=q_n-h/(2n^2)$ on a finite graph of density $h$, or the
limiting score of arbitrary orders. At $\epsilon=0$ take $r\downarrow0$.
All limits include the closed endpoints.

In particular, for the two row classes of size $.21$ and column
class $.58$ with probabilities $.82,.86$, $H=12789/62500$.
[Exact arithmetic](void.log) with $F\le B_+$ gives
$q<.041$ at distance zero, and **$q<.04372$ on the entire closed
ball of radius $.000028$** using $r=.0065$. All centered kernels
of sizes $.42,.58$ with the same bounds $c,d$ and $H$ qualify.
Neither membership in that ball nor a cut-norm estimate follows
from the two moments alone. For exact positive support, the older
[support theorem](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
also implies the bound at zero by comparing its complementary
integral to $d$ times the biclique integral. The ball result allows
support to change, including nonbipartite originals.

## Proof

Use a common pullback with cut error at most $\epsilon$ (or pass
down to it). In finite graphs each label is an atom of mass $1/n$
before extension and can be split between the parts. Cross originals
have mass $h_c\le H+\epsilon$, since the test is one rectangle.
Original internal mass $i=h-h_c\le\epsilon$ by the two diagonal
squares with factor $1/2$. Put $D=z-h_c$. Keep the actual original
and complete sequence of inserted pairs, with both internal graphs,
their endpoint unions and all fills. Split the event measure of an
edge by the fractions of its two labels in the parts, keeping its
post-event state for all fractions. No new ordering of split
originals is required. Both internal suffix clocks start at zero.

The original slots give $h^2/2+h/(2n^2)$. Internal originals can
score at most $i(1/2-h)$ more. At suffix cross fills use $h_c$ per unit
of fill, for at most $h_cD$ even when diagonal pairs are unavailable.
Together, after subtracting the finite correction, these give
$z^2/2-D^2/2+i/2-i^2/2$. Only crossing originals on internal suffix
events remain. They are counted on the same history.

Write $u,v$ for the masses of inserted suffix edges inside the parts.
During an event use interpolated masses no greater than the actual
post-state masses. For a vertex in $A$, let $N$ be its current
internal suffix neighbors in $A$, and $L$ its live original neighbors
in $B'$. There is no original on $N\times L$, or a live edge would
be triangular. This remains true for split labels, including the
absent diagonal. Thus $c|N||L|\le\epsilon$. The same bound holds
with the sides reversed. Vertices of internal suffix degree at
least $r$ together account for at most $\epsilon/(cr)$ live cross
mass by integration over the two parts. The inequality permits
overcounting edges with both endpoints high.

If $t$ is the mass of these vertices on $A$, then
$u\le t^2/2+ar$, since edges incident with the rest are bounded
by the sum of their degrees. Consequently the two low-degree
masses are at most $a-x,b-y$ where
$$
 x=\sqrt{2(u-ar)_+},\qquad y=\sqrt{2(v-br)_+}.
$$
The low-low rectangle contributes at most
$d(a-x)(b-y)+\epsilon$. For the special two-row kernel one can
retain the actual low row masses $l_1,l_2$ and low column mass $l_B$:
the price is $(.82l_1+.86l_2)l_B+\epsilon$ by the single union
rectangle. No exchangeability of active labels is needed.

Before their respective thresholds the two internal clocks spend
at most $ar+br=r$ mass at price $h_c$. On all remaining increments
the clocks are $x\,dx$ and $y\,dy$. Append any unused portions of
the two clocks with zero actual reward. The integral of
$(a-x)(b-y)$ over these increments is at most
$F(\min(a,b))-z^2/2$ by the [pooled identity](../ranks/README.md),
since the clipped clocks form one monotone path. Their total length
is at most $1/2-z$. This proves (1), with no use of an optimality
hypothesis on the order.

For limits take common pullbacks of each finite original and the
comparison kernel, allowing arbitrarily small excess cut error.
The right side is continuous in that error for fixed $r$. For all
marked realizations use the disjoint-pair sampling argument of
[the limit reduction, Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Sampled prefixes converge in cut distance to the designated kernel,
all chronological constraints hold almost surely, and the limiting
sample score dominates the credited score. This also explains why
a binary sequence converging only in cut distance is covered.
