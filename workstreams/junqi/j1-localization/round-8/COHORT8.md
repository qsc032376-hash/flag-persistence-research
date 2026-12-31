# H42 · A second proof by deleting only the lowest cohort

This proof does not require the extension of the R7 grid acceptance
test beyond a half. It gives a different sufficient criterion, allowing
arbitrary compatible original edges among the discarded labels.

Delete any measurable part of mass $0\le e\le.020$. In the core
normalized to one, assume a proper split of smaller mass
$\alpha\in[.4938,.4943]$, larger mass $\beta=1-\alpha$, relative
omission caps $k=.445,l=.035$ in that order, and relative mean
in $[m,M]=[.0274,.0277]$. Each exterior vertex attaches only to
the larger side, with original degree into it at most $.24$ in
normalized core units. Then
$$
                 V_W\le .043614404133491 < B_* .
$$
For the four [Correlated examples](CORRELATED8.md) delete only
$X$. The smaller side becomes $(a-x)/(1-x)$, the mean is
$1-(h_0-xd_X)/((a-x)b)$, and the two caps are bounded by
$1-d_Y/b$ and $1-(f_--xd_X/b)/(a-x)$. The last bound uses
the actual regular selections of $X$ in every column. The deleted
degree is $d_X/(1-x)$, entirely into $B$. The [exact replay](correlated8.py)
checks these inputs and gives the stronger
$.043386908374980$ at $e=.0115$. The [direct proof](CORRELATED8.md)
also covers correlations where this projected degree condition
is unavailable.

## Proof

Use the [R7 stop estimate](../round-7/STOP7.md), with its
parameter-dependent terms recomputed here. Put $a_0=.4938$,
$z_0=a_0(1-a_0)$ and $c=1-e$. The [unchanged R7 program](../round-7/focus7_grid.cpp)
on $(200,50,89,7,4938,4943,274,277)$ gives
$U=.043118017180540$ for the normalized retained history, by
[the ordinary-cap comparison](../round-7/FOCUS7_CLOCK.md). The
upper product here is $.4943\cdot.5057$. Only in this role do
we drop shared exterior witnesses. This gives $c^4 U$ on four
retained labels.

In the one-exterior-label role, order core originals first and
use the actual column and row contacts of one deleted root.
At contact rank $s$ in core units the contacted rectangle has
dead originals and area at least $\beta(s-\beta)_+$. Thus
core-original credits at contacts integrate to at most
$T=(1-a_0/2)/4-z_0m/2$ by [H37 §2](../round-7/FOCUS7.md).
At the first strict crossing of $s=\beta+l\alpha$ all spokes
are dead since each column misses at most $l\alpha$ of the rows.
Here even $.24$ is smaller than the threshold. Let $x,y$ be the
retained internal radii then. The live cross fraction is at most
$$
 L=(1-x)(1-y)+kR_l(x)+lR_k(y)
$$
by the selected endpoint bound of the R7 stop proof. Since
$l>M$, cutting the subsequent linear contact envelope at this
live bound saves at least $a_0^2(1-l-L)_+^2/4$. The spokes
can earn during earlier core suffix steps only. The excess over
$T$ is therefore at most
$$
 .24[M/4+(x^2/4+(1-a_0)^2y^2)/2]-a_0^2(1-l-L)_+^2/4\le .009 .
$$
The [receipt](certificates/correlated8.log) uses 46 closed dyadic
leaves with the R7 outward retreat enclosure. In particular the
no-remaining-spokes case uses no estimate requiring $.225$ as
opposed to $.24$.

Average this bound over the normalized exterior measure and
allow at most two credits per four-set with at least two such
labels by [R4](../round-4/FOUR_LABEL.md). The resulting bound
$$
 c^4 U+ec^3 W+(1-c^4-4ec^3)/12,\qquad W=T+.009,
$$
increases in $e$ since its derivative is
$c^3(W-4U)+3ec^2(1/3-W)>0$. Substitute the stated endpoints,
using just $U$ if $e=0$. The strict stop uses the right limit
at a plateau, or a vanishing extra slack in samples as in R7.
No separate optimization of the other cohort's time is used.
