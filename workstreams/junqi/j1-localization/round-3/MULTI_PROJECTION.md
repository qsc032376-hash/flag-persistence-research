# H20 · Projecting onto all initial deletion sets

[The Gram identity](GRAM_RESIDUAL.md) applies to finitely many
directions. Here a continuum of nested sets permits an explicit
elimination. Use $a=\alpha_*$, $z=a(1-a)$, $s_0=(1-4a)h+z$,
$s=D_*$, $X=f-2h$, $V=\int X^2$.

**Theorem.** Consider convergent finite originals and any deletion
sequence whose first limiting fraction $t\in(0,1)$ was removed at
current degree at most $m$ times current order, with $0<m<1/2$.
Set $\beta=1/4-m/2$. For any $\lambda\ge0$, put
$\xi=2h-m-\lambda a-\beta t$. If $\xi\ge\beta t(1-t)$, then
$$
 V\ge \lambda(s_0-s)-z\lambda^2+
       \frac{t}{1-t}\xi^2+\frac{\beta^2t^3}{3}.                \tag{1}
$$
In particular for the same $t,\lambda$ the gain over
[TILT (1)](../refinement/TILT.md) is $\beta^2t^3/3$ in this domain.
The additional term requires the whole chain of prefixes. The
theorem makes no assertion that every collection of saturated
bounds is realized.

## Proof

Use the deletion order to parametrize an interval of length $t$
with the earlier labels first. For every initial set of mass $u\le t$
the original degree integral counts the edges removed in these
steps once and internal edges a second time. The sum of the current
degree caps and Mantel give
$$
 \int_{[0,u]} f \le m(u-u^2/2)+u^2/4+o(1).
$$
The error is uniform. At integral lengths the cap sum correction
is $mu/(2n)$, splitting a vertex adds at most $O(1/n)$ and an
$o(1)$ difference of lengths affects bounded integrals by $o(1)$.
When only the limiting length is $t$, one can truncate or pad by
this difference. Hence for each fixed nonnegative decreasing affine
weight $w$ on $[0,t]$, extended by zero off it,
$$
 -\int Xw \ge \int_0^t w(v)(2h-m-2\beta v)\,dv-o(1).
$$
Indeed integrate the cumulative inequalities with measure
$-w'(u)\,du$ plus an atom $w(t)$ at the endpoint.

Choose an asymptotically optimal prescribed cut $A$. Use the single
dual function $Y=\lambda(1_A-a)-(w-W)$ with $W=\int w$. The
cross term in $2\int XY-\int Y^2$ includes
$2\lambda(\int_A w-aW)$. Dropping only the nonnegative overlap
gives in the limit
$$
 V\ge \lambda(s_0-s)-z\lambda^2
   +2\int_0^t w(v)(2h-m-\lambda a-2\beta v)\,dv
   -\int w^2+W^2 .
$$
Thus the cost of possible cut mismatch is included exactly once.
Take $w(v)=\xi/(1-t)+\beta(t-2v)$, nonnegative by hypothesis.
Then $w-W=2h-m-\lambda a-2\beta v$ on the support. The last
three terms reduce to $\int w^2-W^2=t\xi^2/(1-t)+\beta^2t^3/3$.
This proves (1) without differentiability of a limiting order.

## Exact box application

[projection_boxes.csv](projection_boxes.csv) uses IDs starting at
one in [the parent ledger](../refinement/remaining_boxes.csv).
Take $a_-=.43258404247009$, $a_+=.43258404247010$ and
$z_\pm=a_\pm(1-a_\pm)$ from the
[split enclosure](../../effective-local-radius/curvature_certificate.json).
On a parent $[l,u]\times[L,U]\times(d,D]$ use
$\delta=(1-4a_+)U+z_--u$. All cutoffs of the
[staged run](../refinement/CORE_OPTIMIZATION.md) are at most
$m=4/11$. For a rational $t$ replace $s_0-s$ by $\delta$, $z$
by $z_+$ in the negative term, and $\xi$ by
$2L-m-\lambda a_+-\beta t$. Enforce the same lower test on this
last expression. The resulting right side is quadratic in
$\lambda$. Its coefficient is $-z_++a_+^2t/(1-t)<0$ for the
tested lengths. The script clips the stationary point to the
allowed interval. If the resulting lower bound is at least
$L-4L^2-d$, then the strict lower face $\sigma>d$ precludes
deleting a limiting fraction $t$ or more. This proves a retained
mass strictly above $1-t$.

The file has 313 improved floors out of 710 input rows. The
others preserve the inherited floor. Each new entry needs only
its displayed $t,\lambda$ and bound. Failed trials select further
trial lengths and carry no exclusion. These conditional floors
overlap the structural exclusions in
[GLOBAL_RECERTIFICATION](GLOBAL_RECERTIFICATION.md). Counts are
never added. The independent fixed-cutoff runs used there do not
inherit the size of a different staged core.

Run `python3 -BS multi_projection.py` to compare the ledger and
check both Focus applications and L18. See [log](multi_projection.log).
