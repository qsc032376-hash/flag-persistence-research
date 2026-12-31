# H33, M49 · Continuous overlay on the Round V ledgers

These two counts are independent. They refer to the [E6
chart](certificates/e6_round6.csv) and the [prescribed-edit
cover](remaining_boxes_v5.csv), respectively. Counts here are
**before any separate supplements**. They are by original ID.
No assumption of realizability, volume weighting or summation of
overlapping parametrizations is used.

## E6, three whole cells for every suffix

On every original with a fixed maximum-degree pivot, its independent
neighborhood of mass $p$ sends $p(1-p)-D$ original mass across the cut.
If $I$ is the remaining internal original mass, the degree sum on
the complement is $p(1-p)-D+2I\le p(1-p)$. Thus
$$
                 h\le 1/4-D/2.
$$
This applies on **both** orientations with no assumption on the size
of $p$. On each of IDs 55, 59 and 62 the lower endpoint $D=3/32$
therefore gives $h\le13/64$. Apply the [new price](E6_PRICE.md)
and its stated low-density dependency. This proves
$$
 V_W\le .043726 < .04372729422144104836 < B_*,
$$
including equality at $h=13/64$, $D=3/32$ and every other closed face.
Here and below use the [certified biclique
comparison](../../effective-local-radius/SPLIT_CURVATURE.md).
The all-order margin exceeds $.00000129422144104836$. At $D=1/16$
this inference would fail, as checked in the negative control.
The cell reduction is a score comparison and makes no claim of
structural infeasibility.

The E6 ledger keeps the full old indices, $h,\sigma,x,y,D$ and both
status fields. Use the [original canonical
chart](../../e6-final/domain/README.md) including the extra zero
coordinates, with the unchanged $10^{-3704}$ threshold.
The cap in each row is the better of its existing bound and the
largest relevant density price through its upper endpoint.
Use the preceding closed slab on a shared right endpoint.
Thus 51 arbitrary-suffix cells become **48**, while 39
maximizer candidates become **36**. The earlier
[ID 5 reweighting](../round-5/ROW5_ALL.md) is retained, as are
the separate global-only tests. The new history price also
supplies a stronger universal input to the same reweighting.
The unrestricted designated upper is now $.044831038869781378$.
The [row 66 supplement](ROW66_ROUND6.md) does not remove that row.

## Improved reweighting condition retaining the cubic moment

Use the independent maximum-degree neighborhood $S$ of mass $p$,
with original mixed mass $X=h-I$ and full degrees $f$. On the
complement use $d,g$ for original degrees to $S$ and to its
complement. Define $Z=\int d(p-f)$ there. By
[Round V §§1–3](../round-5/INDEPENDENT_PRICING.md),
$$
 Z\le \sigma,\qquad
 (2p-1)Z\le h(h-p(1-p))+p\sigma,\qquad
 \int d^2\ge p(X-I)-Z .                                          \tag{1}
$$
Indeed $\int d g\le pI$ by disjoint neighborhoods on internal
edges. The mixed contribution to weighted Mantel has the factor
$p-f\ge2p-1$ on $S$. Also $\int_S f^2\le(1-p)X$ and on the other
side $\int f^2=pX-Z+\int d g+\int g^2\le pX-Z+I$, proving the first
inequality. All terms refer to the same budget.

For an all-order score at least $B_0=.043727$ put
$$
 T(p)=\max_{w=.60,.62,\ldots,.90}
       \frac{B_0-.044832(1-p+pw)^4/w^2}{1-w}.
$$
The [weighted disjoint-label comparison](../round-5/INDEPENDENT_PRICING.md)
uses the weight $w$ on $S$. The universal density upper above
applies to the reweighted graph. For this question one may take
$p\le2/3$ by the same Round V theorem. For a global maximizer
instead use $p\le5/8$, $w=1$ and
$T(p)=(4p-2)\cdot.04372729422144104836$, restricting to $p\ge1/2$.
Both tests require for the chosen $w$ that
$$
 T(p)\le p^2X/2-\frac{[p(X-I)-Z]_+^2}{3X}-hI/w .
$$
Here the square uses $\int d^3\ge(\int d^2)^2/X$ and the counting
of mixed originals against insertions in $S$. The all-order test
uses a maximizing weight for $T(p)$. The other test uses the
one-sided variation at the global optimum. On the remaining range
$h\ge13/64$ we have $h/w\ge p^2/2$ in each test, and
$X\ge h-(1-p)^2/4>0$. At fixed $h,p,Z$, increase $I$ from zero,
writing $v=[p(X-I)-Z]_+/X\in[0,p]$. The right-hand derivative
is $-p^2/2-h/w+4pv/3-v^2/3\le p^2/2-h/w\le0$. We may thus
impose
$$
 T(p)\le p^2h/2-\frac{[ph-Z]_+^2}{3h}.                           \tag{2}
$$
The right side increases with both $p,h$ at fixed $Z\ge0$.
For instance the $h$ derivative is at least $p^2/6$ and the $p$
derivative at least $ph/3$.

On a closed cell $p\in[l,u]$ of width at most $.001$ with $h\le b$,
use $T(l)$ on the left of (2) and $u,b$ on the right. A negative
radicand below is impossible. Otherwise with
$$
 z_0=\left[ub-\sqrt{3b(u^2 b/2-T(l))}\right]_+
$$
we have $Z\ge z_0$, so (1) gives
$$
 \sigma\ge\max\{z_0,\ b(1-u-b/u)+(2l-1)z_0/l\}.
$$
The weighted term $h(1-p-h/p)$ decreases on this domain in both
arguments. For $p\le1/2$ the separate value at $p=1/2$ without
$Z$ follows from weighted Mantel with that degree cap.
The minimum of these lower bounds covers all orientations. Square
roots are taken upward, final floors downward, both at scale
$10^{12}$. This retains the nonlinear square in the moment test
before discarding the internal mass and does not add two prices for
one triple or any death.

## v5 candidate overlay and replay

Keep all 416 distinct v4 all-order inputs. For the 13 previously
global-only exclusions leave that input empty and retain its old
rule and margin field for traceability. Thus the new global tests
start with exactly 403. Original IDs and exact endpoints come only
from [v4](../round-5/remaining_boxes_v4.csv). The edit and density
coordinates of each residual are closed outer intervals and the
defect coordinate uses a strict lower and a weak upper endpoint.
The following are the results before any independent overlay.

| Scope | In | Newly closed | Smaller outer box | Unchanged box | Out |
|---|---:|---:|---:|---:|---:|
| Arbitrary suffix | 416 | 11 | 67 | 338 | 405 |
| Global maximum | 403 | 11 | 71 | 321 | 392 |

DENSITY excludes IDs 93 and 141. DEFECT excludes IDs
200, 281, 377, 471, 546, 602, 648, 684 and 710 using the new
[defect corollary](E6_PRICE.md#joint-defect-corollary) at
$\sigma\ge.037$. These have the same all-order upper and
minimum margin as the three E6 exclusions. No further whole
exclusion is credited to the reweighting rule. TAIL entries
retain only the remaining ranges, enlarged to include $h=13/64$
or $\sigma=.037$ as appropriate. CUBIC-TAIL uses (2) with an
additional $10^{-12}$ subtraction from the floored lower to
encode the strict endpoint. In particular no tiny positive
threshold is converted to zero. A score field on an open input
gives the unconditional density ceiling. There is no claim that
the remaining projected coordinates admit any graph or time order.

Run these checks with Python 3.10+ from this directory.

~~~sh
python3 -BS verify_e6_price.py | diff -u certificates/e6_price.log -
python3 -BS verify_e6_isolates.py | diff -u certificates/e6_isolates.log -
python3 -BS global6.py | diff -u certificates/global6.log -
~~~

The first script checks every price and history slab. The second
checks the continuous row 66 subregions. The third consumes the
verified price receipt, checks both parent hashes, verifies the
price interfaces, recomputes both overlay ledgers and compares
every byte. The option --write regenerates the ledgers. The
certificates do not constitute formal verification of continuous
proofs. All score claims are designated-prefix results.
