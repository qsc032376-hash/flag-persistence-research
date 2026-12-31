# H24 and M23 · Extreme row omissions under arbitrary histories

**CLOSED-ALL for the fourth-round escape.** We obtain $V_W<.043649245$
for the original input, and a strictly separated continuous family.
All scores here refer to designated originals. The stationary comparison
in [M21](UNIFORM_DELETION.md) uses a different benchmark.

## Profiles in probability units

Use a proper bipartition, smaller side A of mass $a$, $b=1-a$,
$z=ab$, $D=z-h$, $\kappa=D/z$. Normalize each side separately to mass
one. All column omissions are at most $.04$. On the rows keep a
measurable set X of mass at most $\epsilon$ **in row units**. Row
omissions are at most $k$ everywhere, and at most $k_0$ off X. Each
column misses at most $\tau$ of X, again as a fraction of **all** rows.
The following closed profiles admit these strict all-order ceilings.

|profile|$a$|$\kappa$ or $D$|$k$|$k_0$|$\epsilon$|$\tau$|upper|
|---|---|---|---|---|---|---|---|
|X|.47|$D=.009$|.58|.025|.03|.04|.043649245|
|Y|[.4687,.475]|[.0357,.0378]|.63|2/75|1/30|.02|.043662600|
|Z|[.4687,.475]|[.0357,.0378]|.70|2/75|1/30|.02|.043719357|

In X the last constraint is automatic. In particular, no regularity
or independence between different missing sets is needed. In Z the
maximal omission can actually be .55, .60, .65 or .70. For each value
use the fixed example below with the same $h,r,t$ and change $d$ to
$b(1-k)$, adjusting ordinary degrees accordingly. The check uses
biregular bands, obtainable by circular intervals after normalizing each
class. Rational subdivisions give finite realizations. A cap above
one half by itself does not certify a proper coloring.

## A pointwise inequality for extreme rows

Use the labelled history and normalization of
[Round IV (5)–(6)](../round-4/SEVEN_REGION_CLOCKS.md) and the
[layered incidence proof](../round-4/BILATERAL_CONCENTRATION.md).
Here $x,y$ are internal radii, $U=1-x,V=1-y$, and $y+w$ is the
mass of active columns (positive installed internal degree). Write
$\ell$ for live original cross mass in cross units, $E=\ell-UV$,
$l=.04$, and $P$ for the selected-row bound against width $V$
in (6). The selected rows are the highest $x$ fraction by current
internal degree, with ties split measurably.

For **each row**, let $p$ be its active-column live degree. The
column graph cannot contain an installed edge between two columns
both live to this row. The support of these lives has measure at
least $p$. Therefore
$$
 y^2\le (y+w)^2-p^2,\qquad p\le w+\sqrt{2yw}.
$$
This is a capacity bound on one actual graph. For conditional marks
the product of two positive live probabilities and the installed
edge probability must vanish almost everywhere, by conditional
independence and the witness test. The same calculation works on
finite sides, including the diagonal in the forbidden square.

Write $\gamma_m(y)=(y+m)/(y-m)$ for $y>m$. The mass of active
columns of internal degree at most $m$ is at most $\gamma_m(y)w$
by the low-degree count of Round IV (3) and the paragraph following
it. Against an ordinary row a live active column has degree at most
$k_0$, since all its internal neighbors must be missing to that row.
Each active column has at most $l$ live degree, by testing one of
its internal neighbors. Hence for $y>k_0$,
$$
 \ell\le U(V-w)+P+l\gamma_{k_0}(y)w+
             \epsilon(w+\sqrt{2yw}).
$$
The first two terms concern inactive columns only. The last two
bound disjoint row classes on active columns. With
$T=U-\epsilon-l\gamma_{k_0}(y)>0$ complete the square in $\sqrt w$:
$$
 E\le P+\epsilon^2 y/(2T).                                      \tag{1}
$$
For $y>k$ one can instead use $p\le\gamma_k(y)w$. Thus
$T(y-k)\ge2k\epsilon$ gives $E\le P$.

There is a second upgrade. An active row with live degree $j>k_0$
has all internal neighbors in X. They must all miss each of its live
columns, so its internal degree is at most $\min(\epsilon,\tau)$.
Use this threshold in the row-layer computation in place of
$\epsilon$. The *population* in (1) is still $\epsilon$. The
transposed layer bound retains the actual population cap too. The
column ordinary cap equals $l$, so no exceptional columns are needed.

## Audit for $k>1/2$ and continuous comparison

The retained proof uses properness as an input. The degree counts
and layer-cake estimates in Round IV use $0<k,l<1$. For the
[trim and strip estimates](../round-3/CONSISTENT_CLOCKS.md), the
threshold in the trim formula lies strictly below one. Strip options
are only used at the positive slopes specified there, using the
zero-price test or $c>k$ on the row side. No division by $1-2k$
occurs. Selected rows have original mass at least $(1-k)x$ and
$x-\kappa$, and live mass at most $kr_l$ where
$r_l=\min(x,l C_l(x))$. Thus the three dead bounds in (6) still
hold, including the now vacuous $(1-2k)x$. The code takes a
nonnegative dead lower. For the joint signed live bound involving
$UV+(1-2k)x$, the minimum uses largest $y$, then the smaller
of the two affine endpoint values in $x$ even for negative slope.
In the separate dead lower the negative-slope **row term is dominated
by zero throughout** and can be discarded. Every use of two bounds
for the same mass is a minimum of uppers or maximum of lowers.

Specifically [extreme5.py](extreme5.py) uses the elementary helpers
of the Round IV certificate, keeping the signed incident-cell
recurrence and the rounding rules of (5)–(6). For lower grid indices
$i,j$ the variable rem is $n(j-nk_0)$ times a lower bound on $T$
using $1-(i+1)/n$ and $y=j/n$. Use (1) only when $j>nk_0$ and
rem is positive. Its numerator uses $(j+1)/n$ for $y$. Round the
additive term up in units $1/(n^2\,10^7)$. Test the stronger zero
addend using the same lower $T,y$. Layer thresholds have integral
numerators. The three radius and fill grids $(n,F_0)$ are
$(200,48),(300,72),(300,72)$. The input parameters, terminal rational
potentials $L$ and upward score roundings are in the
[receipt](certificates/extreme5.log). For each profile take
$$
 F(a_-)-D_-^2/2+\max(z_-L,z_+L)
$$
using $z_\pm=a_\pm(1-a_\pm)$, $D_-=z_-\kappa_-$ or the exact
$D$ for X. The decreasing split branch and rational series bound
are from [the split certificate](../../effective-local-radius/SPLIT_CURVATURE.md).
The signed grid bounds the integral along every increasing history
by the trilinear derivative argument in Round IV. In particular it
does not allow relabelling columns during an idle window. The
finite convention is $q_N-h/(2N^2)$ for post-insertion credits.
The marked-law bound is exact in the limit, with no unpriced
discretization error. At a finite slot the actual internal mass
dominates the interpolated one, so the forbidden-square count still
holds. On artificial terminal increments the live mass is zero.

## Application and closed cut neighborhood

Take $a=.47$, $b=.53$, full rows of mass $r$, exceptional rows of
mass $t$ and degree $d$, and remaining rows of degree
$u=(h-rb-td)/(a-r-t)$. Columns have degree $v=h/b$. At
$(h,r,t,d)=(.2401,.01,.0127,.225)$ one has
$\sigma=h-rb^2-td^2-(a-r-t)u^2-bv^2=3606766607/474138000000$.
Profile X applies even if the holes from X are distributed unevenly
between columns. The absolute gap exceeds $.00007804$.

Next allow the entire product
$$
 h\in[.24007,.24013],\quad r\in[.005,.025],\quad
 t\in[.011,.015],\quad d\in[.20,.25].
$$
Require also that every column misses $t(1-d/b)$ whole mass from X,
as in the cyclic construction. This family satisfies Y. Its parameters
need not all lie in the Focus defect interval. For **any** triangle-free
graphon at cut distance at most $2\cdot10^{-9}$ from any such law,
$$
 V_W<.043711.                                                     \tag{2}
$$

Indeed allow a common pullback with rectangle error
$\delta=2.01\cdot10^{-9}$. Discard rows whose absolute omission
into B increases by more than $.00002$, and columns where the same
happens into A or into X. Each of the three exceptional sets has
mass at most $w=.000101$ by a single rectangle test. On the retained
rectangle all absolute caps have increased by at most $.00002$.
Its sides have masses in $[a-w,a],[b-2w,b]$. Its hole mass is between
$.00897-\delta-.33w-2w(.00903/b)$ and $.00903+\delta$ by first
restricting the **reference law**, then comparing once. The script
checks all Y conditions on this rectangle with the normalized side
and relative cap conventions above.

Retained internal originals have unordered whole mass at most
$\delta$ by testing each of the two side squares (divide by two).
Demote them to the first suffix positions on the retained graph.
Order all retained cross originals first. Prefix success between
cross originals remains unchanged in aggregate. Cross against a
demoted event earns every comparison by original triangle-freeness,
and the graph from the old prefix end onwards is unchanged.
Thus the cost is at most the discarded original-source mass times
$1/2$, hence at most $\delta/2$ in whole units. This argument also
follows by sampling the colored marked law and passing to a limit
on the demoted cross prefix. Its normalized limit is the proper
retained rectangle even if finite samples fluctuate at a cap.

For retained mass $c$, comparisons touching discarded labels are
bounded separately by $(1-c^4)/12$ via the
[four-label bound](../round-4/FOUR_LABEL.md). Hence the upper is
$c^4(.043662600)+(1-c^4)/12+\delta/2$, maximized at $c=1-3w$.
This proves (2), including arbitrary correlations and small nonbipartite
contamination. It is independent of [the multiple-root argument](MULTIROOT_ATTACHMENT.md).
