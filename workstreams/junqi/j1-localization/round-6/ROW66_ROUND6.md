# M48 · Blocking advances from low-degree labels in E6 row 66

**The full row remains open.** Keep the [fixed canonical
pivot](../../e6-final/domain/README.md), with maximum degree $p$
equal to either $x$ or $y$,
$$
 x\in[7/16,1/2],\quad y=1-x,\quad h\in[7/32,1/4],\quad
 10^{-3704}\le\sigma\le 1/128,\quad D\in[0,1/32].
$$
Keep the chart's zero extra coordinates and all its incidence
conditions, including $I=h+D-p(1-p)$ for internal original mass.
The general all-order cap here improves to $.044831038869781378$
by [the new history price](E6_PRICE.md). The previous upper was
$11244256319404501/250000000000000000$.

Two closed subdomains have the stronger designated upper
$$
                       V_W\le .043702 < B_* .
$$

1. A prefix at unordered edit at most $\epsilon=10^{-10}$ from
   a complete bipartite graph of side masses
   $a\in[.40302,.40306]$, $b\in[.56248,.56252]$, with the other
   labels isolated. This test uses any such coloring, independent
   of the canonical pivot. It works even outside row 66.
2. Every member of row 66 with
   $h\le .226709800857153120391347862330604300$. In particular
   this goes just **above** the positive-density zero of the
   weighted Mantel slack at $p=9/16$. The excess above that root
   is less than $10^{-36}$. The structural argument behind the
   first domain also treats the weighted equality case.

The [exact checks](verify_e6_isolates.py) include a real member of
the first domain with $a=.40305,\ b=.5625$ and the rest isolated.
It has $h=72549/320000$ above the second cutoff, $\sigma=h(1-a-b)$,
$p=b$ and $D=b(1-a-b)$. Thus the first test covers more than the
thin low-density slice.

## 1. A contact bound on every level

Use a fixed coloring $A,B,E$ as in the first test, $z=ab$, $e=1-a-b$.
Retain as good only crossing originals whose two endpoints both have
opposite original omission at most $r=.00002$ in whole units. The
other originals have mass at most $\epsilon+2\epsilon/r$ by their
total edit and Markov. Every original's last-live slot is at most
$1/2$. In the rank identity (5) of [the price
proof](E6_PRICE.md) write $q=\int T(l)\,dl-h^2/2$. Thus we can cap
all other slots separately by $(\epsilon+2\epsilon/r)/2$ and use
$-h^2/2\le-z^2/2+z\epsilon$.

Rank the good originals by decreasing last live slot. At good rank
$l>0$ mark the first $l$ good originals, using a fractional last
edge if needed. All are live in its actual graph. Let $x,y$ be the
masses in $A,B$ respectively with current within-side degree **above**
$r$. A good mark cannot have such an endpoint. Indeed that endpoint
would have more than $r$ neighbors on its side, and the opposite
endpoint omits at most $r$ there. This makes a present triangle.
The marks thus lie in a rectangle of masses $U=a-x,\ V=b-y$
with $UV\ge l$. Current internal pair mass is at most
$(x^2+y^2)/2+r(a+b)$, by counting all high-high pairs then
charging every other pair to a low endpoint.

For every label of $E$ its current omissions towards this rectangle
must cover every mark. One omitted label covers mark mass per unit
at most $\max(U,V)$. Consequently each exterior label must still
omit at least $l/\max(U,V)$ mass. This is a simultaneous restriction
on the **same** live graph. No claim is made on a death event for
each separate exterior root. Even counting all $AB$ and $EE$ slots,
$$
 T(l)\le z+r+e-e^2/2+
       \frac{(a-U)^2+(b-V)^2}{2}-\frac{el}{\max(U,V)}.
$$
At fixed $l$, reduce the smaller of $U,V$ to give $UV=l$, retaining
the larger. This can only increase the expression. Write $t=l/z$,
$u=U/a,\ v=V/b$. For $0<t\le1$ let
$$
 G(t)=\max_{t\le u\le1,\ v=t/u}
 \left\{\frac{a^2(1-u)^2+b^2(1-v)^2}{2}-e\min(au,bv)\right\}.
$$
Since the full time upper $z+r+e-e^2/2+G(t)$ is nonnegative
(the negative term is at worst $-e/2$), extend to all $l\le z$.
Then
$$
 q\le z^2/2+z(e-e^2/2)+z\int_0^1G(t)\,dt+
           (r+\epsilon)/4+(\epsilon+2\epsilon/r)/2 .               \tag{1}
$$
The sign of $G$ near $t=1$ matters.

Use $N=1000$. In the $i$-th interval for $t$ and $j$-th for $u$,
with $0\le i\le j<N$, take $u\ge j/N$ and
$v\ge\lfloor iN/(j+1)\rfloor/N$. These lower bounds give an upper
on the bracket at the large side sizes for the squares and the
small side sizes and smallest exterior mass for the subtraction.
Take the row maximum, allowing negative values. The integral itself
is nonnegative by testing $u=1,\ v=t$ and integrating
$b^2(1-t)^2/2-ebt$ on the given rectangle. Thus the maximum $z$
can multiply its upper. Use the largest $e$ on the separate positive
term. The [receipt](certificates/e6_isolates.log) verifies (1)
over all 500,500 cells, including rounding, and detects failure
with only ten grid intervals. There are no window approximations.
A shared endpoint is covered by some $i\le j$, choosing the last
interval at one.

All these inequalities first hold for finite graphs with the
correction in [the rank identity](E6_PRICE.md). They extend with
vanishing perturbations of the color masses or edit cap, since
the stated fixed-grid upper is continuous in those inputs.
For marked graphons, sample on the same pullback carrying the
colors and ranks, using the [marked sampling argument](../round-5/INDEPENDENT_PRICING.md#4-limits-and-dependencies).
The proof never changes an installed pair or its witnesses between
levels. In particular the within-side subsets above $r$ stay fixed
on an idle side. All pointwise maxima are upper bounds only.

## 2. Stability at the weighted lower endpoint

Write $f$ for original degrees, $Q=h-\sigma=\int f^2$. Use
[weighted Mantel](../round-5/INDEPENDENT_PRICING.md#2-weighted-mantel-and-an-outside-moment)
to get, for any $P\ge p$,
$$
 0\le h^2-\int_{ij\ {\rm original}}f_i f_j
 \le \mathcal L=h^2-PQ+P^2h\le
 \Lambda(P,h)=h(h-P(1-P))+P/128 .
$$
The middle inequality integrates $(P-f_i)(P-f_j)\ge0$.
The last expression increases in both coordinates on $P\ge1/2$
in the row. Put $P=9/16$ and let $L_0,H_0$ be the consecutive
multiples of $10^{-36}$ ending at the second cutoff. The script
checks $\Lambda(P,L_0)<0<\Lambda(P,H_0)<10^{-36}$.
Thus $L_0<h\le H_0$ is the only part to handle. (The following
argument also works with any $P$ in $[.562499,9/16]$ and the same
slack bounds.) At $P=.562499$ the slack is negative even at $H_0$,
so the true maximum degree must exceed that threshold.

Give vertices probability weight $f/(2h)$. In these units the
triangle-free graph has mass $h'\ge1/4-\mathcal L/(4h^2)$.
A maximum weighted-degree neighborhood is independent. If its
mass is $m$ and the complement has internal edge mass $i$, its
complement degree sum gives $h'+i\le m(1-m)$.
Consequently the internal mass is at most $1/4-h'$ and the
missing cross mass at most $2(1/4-h')$. This is a weighted edit
at most $3\mathcal L/(4h^2)$ to a biclique. The argument applies
on finite graphs with arbitrary weights, avoiding any requirement
that a graphon attain its maximum degree.

Discard labels with $f\le\tau=\epsilon/2$, making them isolated in
the test object. Their incident originals cost at most $\tau$. On
the rest each weighted pair costs at least $\tau^2/(4h^2)$ times
its ordinary measure. Hence the edit is at most
$\tau+3\mathcal L/\tau^2<\epsilon$. For the remaining side masses
$a\le b$, this implies $|ab-h|\le\epsilon$,
$|ab(a+b)-Q|\le4\epsilon$ by the $L^1$ degree bound. Therefore
$$
 ab\,|(P-a)(P-b)|\le \mathcal L+7\epsilon,
$$
by replacing $h,Q$ in the polynomial for $\mathcal L$.
Since $a\le\sqrt{H_0+\epsilon}<.477$, the script checks
$|P-b|<10^{-6}$, then $a,b$ belong to the first rectangle.
For a limiting sequence work with the actual weighted cuts in
the samples, taking a subsequence of their masses. All inequalities
used to enter the rectangle have slack. This proves the second
domain without a weighted compactness assumption.

## 3. Remaining cases

The [independent degree thresholds](certificates/global6.log) from
$\Lambda\ge0$ retain restrictions on both orientations beyond
$H_0$, for example $p>.548$ through $h=.229$. Keep these together
with all [inherited conditions](../round-5/ROW66_ROUND5.md).
There is no proof that larger slack forces this particular rectangle
or a comparable joint bound on contact capacity. A remaining
sufficient step would be to propagate (1) to broader missing and
attachment profiles while controlling the good-mark loss by the
actual amount of simultaneous internal activity.
