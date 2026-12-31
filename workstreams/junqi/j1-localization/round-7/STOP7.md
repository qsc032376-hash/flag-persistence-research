# H37 · Stopping at the column threshold

The low rows of [the third family](FOCUS7_WITNESSES.md) need not
all be deleted. The fourth family explains a limit of this approach.

**All-order theorem.** Delete mass $e$ with arbitrary compatible
exterior originals. Normalize the retained set to one. Require a
proper split with smaller side $A$, larger side $B$ of masses
$\alpha\in[a,1/2]$, $\beta=1-\alpha$, $a=.493$. Use relative
omission caps $k=.40$ on rows in $A$ and $l=.04$ on columns in
$B$, and relative mean $\kappa\in[m,M]=[.025,.027]$.
For a deleted root use $d_A,d_B$ for its original degrees into
the two retained parts, **divided by** $c=1-e$, and put
$d=d_A+d_B$. The last degree column averages over the normalized
deleted population. All endpoints are included.

| $e\le$ | $d\le$ a.e. | mean $d_A$ at most | designated $V_W$ at most |
|---:|---:|---:|---:|
| .013 | .20 | unrestricted | .043725721207837 |
| .023 | .225 | .020 | .043715981466852 |
| .027 | .225 | 0 | .043705272079728 |

All bounds are strictly below $B_*$. The first one even permits
the entire exterior to attach only to the smaller side. At $e=0$
use the retained bound alone.

## Proof

Use the disjoint four-label expansion of [H37 §2](FOCUS7.md).
The normalized retained bound is
$U=.043146116303691$ from the
[signed potential](FOCUS7_CLOCK.md) with parameters
$(400,100,160,16,4930,5000,250,270)$.
The [reader](stop7.py) constructs the potential from the
integer recurrence and also checks the continuous stop bound below.
Only the retained comparison drops premature deaths from exterior
witnesses. It drops them once.

For one deleted root use its actual path. The core contact rank
$s=P+Q$ counts contacts on $A,B$ respectively, including
originals first. Contact credit is bounded by the integral of
$\min(\alpha\beta(1-\kappa),\alpha\beta-\beta(s-\beta)_+)$
as proved in [H37 §2](FOCUS7.md). The integral is at most
$T=(1-a/2)/4-a(1-a)m/2$. Choose $\theta=k$ for the first row
and $\theta=l$ for the other two. At the first crossing of
$s=\beta+\theta\alpha$, let $x,y$ be the internal radii of
the retained graph. Since $P>\theta\alpha$, **all** original
spokes to $B$ are dead. Each such column originally missed at
most $l\alpha$ on $A$. For $\theta=k$ also
$Q>\beta-(1-k)\alpha\ge k\beta$, killing the other spokes.
Use strict crossing in finite orders and limits from above for
a contact plateau. No root can have passed this threshold at
the prefix since $d\le .225$.

The live fraction in retained crossing units at the stop is at most
$$
 L=(1-x)(1-y)+kR_l(x)+lR_k(y),
$$
where $R$ is [R4 (3)](../round-4/BILATERAL_CONCENTRATION.md).
Indeed select the highest internal degrees on relative masses
$x,y$. Among selected rows only those of degree at most $l$
can carry lives, each at most $k$. This accounts for $kR_l(x)$.
Apply the transpose to selected columns and allow the unselected
rectangle in full. This can overestimate live mass. No selected
pair is claimed twice as a loss.

After the stop, retained lives cannot increase. The original
contact envelope on the remaining interval is the straight
line $\beta(1-s)$ since $\theta\ge M$. Capping it by
$\alpha\beta L$ saves the triangular area
$\alpha^2\beta(1-\theta-L)_+^2/2$, at least
$a^2(1-\theta-L)_+^2/4$. Spoke credit during prior retained suffix
events is at most $d$ times the installed suffix mass. Consequently
the net excess over $T$ in these two roles is at most
$$
 d\left[M/4+\frac{x^2/4+(1-a)^2y^2}{2}\right]
 -\frac{a^2}4(1-\theta-L)_+^2
 +1_{\theta=l}d_A\big[1/2-a(1-a)(1-M)\big].
$$
The last term allows all remaining $A$ spokes the entire suffix
after the stop, using its full length as an upper bound. This
explains why the second and third rows need only a mean constraint
in that direction. Payment before and after uses the same actual
contact order. Different roots may cross at different times.

Before the last term the upper is $.0305$ for $\theta=k$ and
$.003$ for $\theta=l$. The dyadic cover in
[the exact log](certificates/stop7.log) has 22 and 148 leaves.
On a closed cell use upper radii for positive terms and lower
radii in the inactive product. Bound each retreat by its
decreasing second-branch value at the left endpoint when wholly
beyond the transition, rounding the square root down. Otherwise
use the minimum of the upper radius and $\sqrt{2r}$ rounded up
at threshold parameter $r$, valid on both branches since the
second branch decreases from the transition. The first branch
is at most the radius and the transition is at most $\sqrt{2r}$.
Both branches agree at transition. This verifies the whole square.

Let $W_1$ be $T$ plus the indicated upper and the averaged last
term, if applicable. Using the same two-credit estimate as
[H37 Sparse](FOCUS7.md) gives
$$
 V_W\le c^4U+ec^3 W_1+(1-c^4-4ec^3)/12 .
$$
Since $4U<W_1<1/3$, its derivative is positive as in that proof.
The reader tests the largest allowed $e$ and rounds up. The marked
limit argument of H37 carries over unchanged. In particular
strict crossings can be taken with an extra vanishing slack in
the two omission caps in a finite sample. Root classes are
chosen first and limiting degrees and averages use bounded
convergence. The retained upper uses the limiting caps on the
closed grid. No finite-size assertion without an error is made.

## Application beyond the two earlier profiles

For the third family delete only mass $.0115$, retaining the
$.0255$ group at degree $.311$. All four pivot cases satisfy the
retained constraints as checked in the final four lines of data
of [the reader](certificates/stop7.log). The deleted spokes are
entirely on $B$, with $d=.192/.9885<.20$. In particular the
**third** ceiling applies. These calculations use only block
masses and degrees, so even arbitrarily correlated omissions
with those data are excluded.
