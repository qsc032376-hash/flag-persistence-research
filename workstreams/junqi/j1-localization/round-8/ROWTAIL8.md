# H42 and H43 · A low tail with no individual degree floor

**CLOSED-ALL.** Let a proper split have row and column masses $a,b$
with $.4996\le a\le .5004$. Let $.24007\le h\le.24013$.
Require relative column omissions at most $.045$ and
$$
     \mu\{i\in A:f(i)< .55b\}\le .012.                          \tag{1}
$$
This is whole-space mass, only on the rows. There is **no** lower
degree bound on these exceptional rows. For every chronological suffix
the asymptotic designated envelope satisfies
$$
                      V_W\le .043720012416069 < B_*.
$$
This covers all four Correlated examples since $.225<.55b<.280$
and the lowest cohort has mass $.0115$. Neither $\sigma$ nor a
specific pivot direction is needed. The restrictions on the other
side and on aspect are important.

## Removing one side's extreme tail

Delete exactly the set in (1), of mass $e$, and put $c=1-e$.
Use normalized retained masses and keep the column labels.
All deleted vertices have retained degree at most $.55b/c<.28$,
entirely on columns. The remaining relative caps are $.45$ on
rows and $.045a/(a-e)\le.0475$ on columns. Relative mean omission
$\kappa$ cannot increase, since the removed rows miss a fraction
above $.45$ and initially the mean is below $.040$.
Writing $z_1=.4996\cdot.5004$ gives
$$
       .0154<4(z_1-.24013-.5004e)\le\kappa
               \le 1-4\cdot.24007<.040 .
$$
Indeed at most $be$ whole omission is lost and the remaining
product is at most $1/4$.

The smaller core side $\alpha$ is at least $.4935$. If columns
are smaller, then $e<.0008$, $\alpha>.4990$, $\kappa>.037$
by the same lower bounds. Use [the unchanged R7 potential](../round-7/FOCUS7_CLOCK.md)
with 400 radius and 100 fill intervals. The [receipt](certificates/rowtail8.log)
covers the row-smaller case using consecutive closed intervals
between $154,180,210,240,280,320,360,400$ in units $10^{-4}$.
One transposed cell covers the column-smaller case.
The checked retained upper throughout is $U=.043387$.
If columns are smaller even $c^4U+(1-c^4)/12<.04352$ by
[the marginal cap](../round-4/FOUR_LABEL.md). At equality of
side masses use rows as the smaller side.

## Improving the one-root bound at larger spoke degrees

Suppose now rows are smaller. Use the [cohort proof](COHORT8.md)
with $a_0=.4935$, $m=.0154$, $M=.040$, $k=.45$, $l=.0475$.
Write $\beta=1-\alpha$, $b_0=1-a_0$. In that proof we may
subtract a further amount during column steps, independent of
the late contact debit. For a deleted root with spoke mass $d$,
if $s$ spokes remain live then no installed pair links their
endpoints to any of the $d$ original neighbors. At column radius
$v$ we have $\beta^2 v^2\le\beta^2-2ds+s^2$. The pre-stop
integral through radius $y$ is bounded by
$$
             d\beta^2 y^2/2-
              [d^2-\beta^2(1-y^2)]_+^{3/2}/3 .
$$
This follows by integrating the smaller quadratic root against
$\beta^2v\,dv$ where the radical is positive, and $d$ elsewhere.
The right side increases with $\beta$ and with $d$ through $.28$.
On the positive branch its $d$ derivative is at least
$(\beta^2-d^2)/2-d^2>0$ since $\beta\ge1/2$. Both terms here
price a **single** spoke role. This is the one-sided version
of [the two-endpoint estimate](ODD8_ATTACHMENT.md).

As a result the [reader](rowtail8.py) uses the same stop as in
the cohort proof, at first strict crossing of $\beta+l\alpha$.
It replaces $d$ by $.28$, uses $\beta\le b_0$, $\alpha\le1/2$,
and subtracts $[.28^2-b_0^2(1-y^2)]_+^{3/2}/3$. The smaller
column radius of each closed cell and a downward integer square
root give a lower on the subtracted quantity. The 100 dyadic
leaves prove excess at most $.013$ on the entire square, hence
$W=.199387825325$ is an upper on the normalized one-root role.
The same monotonicity and limit argument as in the cohort proof
applies. Substitution of $e=.012$ with the four-label allowance
gives the theorem. At $e=0$ only the retained term is used.

## Independent application beyond the previous tail and cap tests

Use the four [cyclic presentations](../round-7/FOCUS7_WITNESSES.md)
with the low populations replaced by
$$
         x=.005,\quad d_X=.185,\qquad y=.031,\quad d_Y=.280.
$$
Keep $h,p,b,q,w,z$ as there, recomputing the regular mass $r$
and bin count $N$ by their defining formulas. Positive bin
sizes and all required integer lengths follow from the common
multiple. The column degrees stay the same. The reader checks
density, degree squares, pivot direction, and the sign and
bounds on internal originals in every case. Thus there is one
example on each of L0L, L1L, H0L, H1L with both strict tails
$.036$. All five [H43](TAIL8.md) small-tail hypotheses fail.
The first six arguments in the R7 witness audit apply again
by the checked inequalities. In particular every deletion of
at most $.027$ leaves a low row, whose degree is below
$.60(b-.027)$, ruling out all five R7 stop or attachment tests
by forced coloring. The estimate for the $.026$ test follows
from this same strict inequality.

Even the [extended rectangle](CORRELATED8.md) would require all
degrees at least $.44\cdot.497>.185$, regardless of the cut.
The four new examples also lie outside the four stated cut balls
since testing the $.005$ lowest rows against the entire space
gives norm difference at least $.005(.225-.185)$ on any coupling.
Nevertheless (1) sees just $.005$ low rows and the theorem
applies. This is an exclusion on a full structural domain, not
an assumption of optimality for any of its realizations.
