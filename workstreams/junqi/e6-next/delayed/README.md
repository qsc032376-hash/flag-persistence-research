# Delayed fills outside the paired degree caps in all three focused cells

**Scope.** We give binary triangle-free prefixes in the interiors of
the three [focused chart rows](../../e6-final/focused.chart.txt), each
with an actual initial suffix segment that does not trigger the
[early-fill checkpoint test](../../e6-final/checkpoint/README.md).
The [paired degree caps](../paired/README.md) fail on every cut, even
after arbitrary deletion of vertex mass at most $1/1000$. This is
stronger than needed to fail their $1/4000$ deletion version.
These facts test the scope of sufficient conditions. They imply
neither benchmark attainment nor failure of a score upper bound.

## 1. A concentrated rectangle and a cyclic set of holes

The entire construction uses unordered whole-graph masses. Fix
$h=.2401$, $\sigma=.007606368$, $M=.12$. Use a bipartite graph with
row mass $a$ and column mass $b=1-a$. The input $m$ is a mass
in the row part. For each pair $a,m$ below define
$$
 \delta=ab-h,\qquad w=\frac{\delta-bm}{M-m},\qquad
 C=\delta-\sigma-wM^2-(b-w)m^2-Mw^2-2w(b-w)m,
$$
$$
 u=\frac{(b-w)^2m^2}{C},\qquad R=w+\frac{(b-w)m}{u}.
$$
The rational checks show $C>0$, $0<m<u<M<a$ and $0<w<R<b$.

| Focused index | $a$ | $m$ | $w$ | Maximum degree $p$ | Canonical missing mass |
|---|---:|---:|---:|---:|---:|
| $(14,17,0,0,0,0,0)$ | .468 | .015 | $16/1875$ | $133/250$ | $2219/250000$ |
| $(15,16,0,0,0,0,0)$ | .490 | .017 | $113/10300$ | $51/100$ | $49/5000$ |
| $(15,16,0,0,1,0,0)$ | .520 | .0195 | $7/5025$ | $1001/2000$ | $47357499/3006250000$ |

Take nested sets $U\subset T$ of rows with masses $u,M$ respectively,
and a set $W$ of columns with mass $w$. Omit the entire rectangle
$T\times W$. On $U\times(B\setminus W)$, omit a biregular mask with
relative density $m/u$. Include every other cross pair. For an
explicit binary realization write $m/u=k/t$ in lowest terms, divide
each of these last two classes into $t$ equal subclasses, and in
subclass $j$ of the first omit exactly the column subclasses
$j,\ldots,j+k-1$ modulo $t$. Choosing an arbitrarily large common
multiple of all resulting vertex-mass denominators gives an exact
finite graph.

The missing degrees are $R,w,0$ on $U,T\setminus U,A\setminus T$,
and $M,m$ on $W,B\setminus W$. Their two totals equal
$\delta=uR+(M-u)w=wM+(b-w)m$. With $f$ the degree in the original
graph, expansion gives
$$
 h-\int f^2
 =\delta-wM^2-(b-w)m^2-uR^2-(M-u)w^2
 =\sigma .
$$
This uses $uR^2+(M-u)w^2=Mw^2+2w(b-w)m+(b-w)^2m^2/u$.
Thus both moments are exactly those specified.

For the canonical chart take a maximum-degree pivot. Its degree is
$p=\max(b,a-m)$ with strict choice of side. When $p=b$ the pivot
neighborhood contains all columns. When $p=a-m$ its nonneighbor
rows have mass $m$ in $U$, all with original degree $b-R$.
Consequently the internal mass in the complement of the
neighborhood is respectively $i=0$ or $m(b-R)$. The missing mass
in this chart is $p(1-p)+i-h$. The verifier checks strict containment
in the specified bins for $32\min(p,1-p)$, $32\max(p,1-p)$ and
$64[p(1-p)+i-h]$. These are chart data only. The actual cut
used in the suffix remains the original bipartition.

## 2. Real delayed histories

Take a fixed mass $.07$ of rows in $A\setminus T$, all full, and grow
a clique on these rows by choosing a single vertex order and joining
each successive vertex to its predecessors. Until the clique is
complete there is no column event or cross fill. The two internal
clocks follow the actual insertions. The active row set grows by
unions and the active column set remains empty. One may now append
all uninserted pairs in any order. The clique time tends to
$.07^2/2>.0019$, and during it the whole missing cross mass is
$\delta>.00001$. The graph is connected, hence its maximum cut
is the original bipartition up to interchange, as follows also
from §3. Thus no early-fill checkpoint bound applies to these
beginnings on any maximum cut. No inference about all possible
continuations is needed for this observation.

## 3. Every alternative cut fails the caps

Write $\epsilon=.001$. After deleting at most $\epsilon$ mass of
arbitrary vertices, two remaining rows have at least
$b-2R-\epsilon>0$ mass of common column neighbors. Two remaining
columns have at least $a-2M-\epsilon>0$ common row neighbors.
Each remaining vertex has positive degree. Thus the retained
graph is connected and its bipartition is unique up to exchange.
Equivalently, all retained rows must have the same color in any
proper coloring by two colors, and all columns the opposite color.
This argument also works for fractional vertex deletions and cuts
on the equal-block blow-ups, by applying it to the retained copies.

Any cut meeting one of the three paired cap conditions would be a
proper two-coloring. Each cap is strictly below $1/2$, so an
original edge internal to one side would have a common neighbor
on the other side and form a triangle. On the unique bipartition
the sets $U,W$ both retain positive mass. The largest relative
missing fractions are therefore bounded **below** by
$$
        (R-\epsilon)/b>.22,\qquad (M-\epsilon)/a>.22 .
$$
Indeed the numerator at a retained vertex drops by at most
$\epsilon$, and the opposite side has not grown. These ratios are
unchanged by normalizing the remaining graph to mass one. In
each paired family at least one cap is at most $.16$, ruling out
both orientations. A complete-support hypothesis also fails since
the rectangle originally on $T\times W$ retains empty area at least
$(M-\epsilon)(w-\epsilon)>0$ in whole-graph units.

## Reproduction

With Python 3.10 or later and assertions enabled, run in this folder

~~~sh
python3 -BS verify.py > actual.log
diff -u replay.log actual.log
~~~

[verify.py](verify.py) uses exact fractions and no external data.
The [log](replay.log) includes both missing masses, relative lower
bounds and surviving rectangle areas. It verifies the scalar checks
in this construction only.
