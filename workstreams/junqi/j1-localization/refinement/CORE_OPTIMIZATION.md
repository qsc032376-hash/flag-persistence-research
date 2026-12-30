# H12 and L01 · Decreasing the cutoff as the deletion proceeds

**Theorem.** For every sequence of triangle-free designated orders
with limiting inferior normalized reward at least $B_*$, run the
size-dependent procedure below. Eventually **every** run terminates
in a nonempty induced bipartite graph. With $r$ its fraction of
vertices,
$$
 \liminf r^2\ \ge\ \frac{152106156168203}{495000000000000},
 \qquad \liminf r>.55433 .
$$
The terminal minimum degree is strictly larger than $10/29$ times
its own order. This changes the deletion rule compared with
[the previous theorem](../contacts/CORE.md). At the old fixed cutoff
$4/11$ the density argument still gives only $.512119777$.
With a separate [admission pass](EXTENSION.md) one can retain at
least $.6175$ with relative minimum degree above $.276$.

All three assertions apply to the actual **full free graphs** of
Betti orders with the same liminf hypothesis, uniformly over fields.
They do not apply to an arbitrary initial segment of such an order.

## Fixed cutoffs

Use $H=.1997$. By [RANK](../contacts/RANK.md) and
[CORE §5](../contacts/CORE.md), $\liminf h>H$ for either kind of
sequence. This uses compactness on a subsequence at the liminf,
including the possibility of equality at $H$.

[threshold_sensitivity.csv](threshold_sensitivity.csv) covers
$m\in\{4/11,.365,.37,.375,.38\}$. The rule deletes a vertex of
degree **at most** $m$ times current size, stopping only on strict
minimum degree or the empty graph. Jin's $k=3$ hypothesis is strict,
including when $m=4/11$. The full eight-class alternative has
terminal density at most $23/121$ as before. For the five-cycle
alternative we use precisely [CORE §§1–3](../contacts/CORE.md)
with its parameter $m$ in place of the endpoint choices. To spell
out the uniformity, $1-4m+5m^2>H>m/2$ throughout the list, and
$L(.84)<H$ in that notation. On $r\ge.84$, all five thresholds
are at most $(3m-1)r$. The three disjoint pair counts, clipping
at $P=m(1-.83(1-r))$ and the two rank endpoints use only these
inequalities, $2-5m>0$, $m<.4$, $P>.315$, $t_0<.172$ and
$C\le3$ there. The finite corrections still total less than $1/n$.
The [checker](core_optimization.py) evaluates the earlier independent
integral and mixed-pair routines on closed rectangles. Each split
bisects an entire coordinate. The test discards only strict density
failure or accepts a score at most $.043726<B_*$ including all
rank integrals before the $1/n$ term. Unfinished branches abort.
The transfer to actual Betti sequences uses the five weakened
thresholds and the nonedge codegree measure in CORE §5, with the
same continuity argument. In particular the fixed-cutoff conclusions
do not require stability of peeling in cut distance.

Mantel and the sum of deletion charges then give the retained square
$(H-m/2)/(1/4-m/2)$. It decreases strictly in $m$ since $H<1/4$.
The weakest step here is allowing every deletion to saturate its
degree cap at the same time as the terminal graph saturates Mantel.
[The reverse construction](core_extremizers.md) tests that relaxation.

## A bound valid below the old homomorphism threshold

Use Jin's theorem as stated in
[Theorem A](https://arxiv.org/abs/1001.2070), now with $k=9$.
A finite triangle-free graph of strict minimum degree above
$m$ times its order for $10/29\le m\le4/11$ maps to the complement
$A_9$ of the eighth power of the 26-cycle. We claim that if
nonbipartite its density is at most
$$
 C(m)=1-4m+5m^2=1/5+5(2/5-m)^2 .                            \tag{1}
$$
Write $A_j$ on $3j-1$ cyclic labels with differences from $j$
through $2j-1$. When one label is unused, rotate to omit zero.
On $1\le i\le 3j-2$ map to
$i-1-\mathbf1_{i>j-1}-\mathbf1_{i>2j-1}$ in $A_{j-1}$.
A gap of length $j$ contracts by at most one, and a gap of
length $2j-1$ contracts by two. Monotonicity in the gap and
the same conclusion for shorter available end segments follow
also by the finite edge checks for all $2\le j\le9$.
Iterate. A nonbipartite image requires a full $A_j$, $j\ge2$.
In terminal units let $x_i$ be class masses and $d_i$ their
completed neighbor masses. Write $d_i=m+s_i$ with $s_i\ge0$.
The sum $E_j=\sum s_i=j-(3j-1)m$ is nonnegative. Three consecutive
neighborhood intervals starting at offsets $0,j,2j$ give
$d_{i-j}+d_i+d_{i+j}=1+x_i$. Hence $x_i\le3m-1+E_j$.
Completion has density at most $(m+(3m-1+E_j)E_j)/2$.
Since $m>1/3$, $E_j$ decreases in $j$ and substitution of $j=2$
proves (1). No assumption that the rectangles are complete is needed.

## A fixed rule for every original graph

Use the upper endpoint $u=i/10000$ of each size slab
$(u-.0001,u]$, descending from 1. Write $L(u)$ for the accumulated
charge above $u$, initially zero. On the slab choose the least
cutoff among $10/29$, multiples of $.00001$ between $10/29$ and
$4/11$, and $4/11$ such that
$$
 L(u)+u^2 C(m)<H.                                              \tag{2}
$$
If none works use $4/11$. Update
$L(u-.0001)=L(u)+m(u^2-(u-.0001)^2)/2$.
Once $10/29$ is reached keep it to zero. The script computes the
strict integer square root for (2), checks nonincreasing cutoffs,
and checks every lower-cutoff slab including the first with
$10/29$. The first change occurs at $u=.8492$, the final change
at $u_0=.7462$. At current size fraction $r$ remove any vertex
of degree at most $m(r)rn$ if possible.

Write $L(r)=\int_r^1 m(v)v\,dv$. The actual deletion cap sum is
the upper sum at mesh $1/n$ and exceeds $L(r)$ by at most $4/(11n)$
by monotonicity. If the process terminates while the cutoff is
$4/11$, it is an ordinary run of that rule through termination,
so the original theorem applies. Otherwise, if the terminal graph
is nonbipartite, (1) gives
$$
 h\le L(r)+r^2 C(m(r))+4/(11n).
$$
The first two terms are increasing in $r$ on each constant slab
since $C(m)>m/2$. Their value at its upper endpoint is strictly
below $H$, including throughout the final constant region.
An empty graph would also satisfy the same upper at zero.
These alternatives contradict $\liminf h>H$. This argument
applies directly to finite full free graphs after the initial
$4/11$ test. It uses no per-graph Betti-to-reward upper transfer.

Finally when $r\le u_0$, Mantel yields
$$
 h\le L(u_0)+\frac{10}{29}\frac{u_0^2-r^2}{2}
               +\frac{r^2}{4}+\frac4{11n},\qquad
 L(u_0)=\frac{17568412407993}{220000000000000}.
$$
Rearrange to obtain the claimed fraction. Larger $r$ is immediate.
The guarantee is for this rule, without an optimality claim over
all possible rules. For a limiting kernel of value at least $B_*$
apply the result to realizing orders and pass retained side colors
and rooted star moments to a common extension as in CORE §4.
Only the closed minimum-degree inequality is claimed in the limit.
