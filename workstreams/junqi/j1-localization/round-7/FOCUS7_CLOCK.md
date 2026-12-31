# H37 · Independent check of the retained chronology certificates

The [controller](focus7.py) reads only the
[leaf receipts](certificates/focus7_cells.csv) and proof programs.
It compiles [the integer checker](focus7_grid.cpp) in a disposable
directory using GNU C++17. Use Python 3.10 or later, for example

~~~sh
python3 -BS focus7.py | diff -u certificates/focus7.log -
python3 -BS focus7_witness.py | diff -u certificates/focus7_witness.log -
~~~

Preserve the sibling round-4 to round-6 directories from the same
checkout, plus the [curvature verifier](../../effective-local-radius/verify_curvature.py)
and [its data](../../effective-local-radius/curvature_certificate.json)
used by the R4 profile reader. The second command verifies the heterogeneous degree
allowances, repeats the R6 retained Mixed bound and checks the
[structural examples](FOCUS7_WITNESSES.md). The first verifies
the new signed comparison for every leaf and for Sparse. Neither
command performs parameter search. The controls reject a missing
leaf and compare four small clocks to the stronger R5 program.
The proof relies on the continuous inequalities below, independently
of those regression tests.

## Leaf coverage

For each of the four cases concatenate the three thousandths
numerators of $(p_0,t,E)$ to get the profile ID. Start with (1)
of [the theorem](FOCUS7.md), rounded outward on scale $G=10^4$,
taking the upper aspect as $1/2$ and the lower omission as zero.
Each leaf stores four scaled endpoints $a,A,d,D$ and either an
infeasibility reason or a radius resolution $n$. For a grid leaf
the remaining fields store the terminal potential, the upper
$U$ on normalized retained score and the lower (3) on $C-V_W$.
Read leaves in preorder. At an internal node bisect the omission
coordinate if its scaled width is at least twice the aspect width,
and bisect aspect otherwise. Take the integer midpoint rounded down
and include the midpoint in **both** children. Reject a split
without two strictly smaller children. Match exact domains in
order and require exhaustion. Thus the tested leaves cover the
closed input rectangle, even on its edges. Every deletion bound
uses the entire outer range of $e$ where the indicated cell may
be relevant. No sum over overlapping exclusions is taken.

## Continuous bound behind the integer recurrence

Use [R4 (5)–(6)](../round-4/SEVEN_REGION_CLOCKS.md), including the
priority tails, and the [R3 strip bounds](../round-3/CONSISTENT_CLOCKS.md).
Here use **real** endpoints $a,A,d,D$, dividing the leaf integers
by $G$. Let $z=\alpha(1-\alpha)$, $x,y$ the internal radii and
$u=1-M/\kappa$ where $M$ is remaining relative crossing omission.
Keep the same installed internal pairs, nested active sets on each
side, and decreasing residual crossing kernel. In particular when a
clock is idle its pair set is unchanged up to null sets. A cell
bounds all actual states there with these data. No state chosen
as an upper need be achievable. At $\kappa=0$ the retained bound
is also valid by taking $M=0$ and completing the artificial $u$
clock after the internal clocks with zero coefficient.

Use $U'=1-x,V'=1-y$, live relative original mass $\ell$,
$E'=\ell-U'V'$ and dead mass $W=1-\kappa-\ell$. In R4 (5)
the rates inside the integral are
$$
 \alpha^2 x E'-H_{1-\alpha}(y)-J_A,\quad\text{its transpose},
 \qquad -z\kappa W .
$$
Use only the **ordinary caps** $k,l$, with no layer information.
The functions trim and strip are R3's upper prices $C_l(x)$
and $p_A(v)$ of R4 (6), evaluated at lower radii and lower
payment widths. Transpose on the other side. Round prices up
on scale $S=10^7$, using integer square root down on the radical
subtracted in trim. For an unavailable price use the sentinel
and skip that option. Use
$r=\min(x,l C_l(x)), s=\min(y,k C_k(y))$ with upper radii
in the first arguments and the rounded prices in the second.
At radius zero use just the upper radius on its cell.
The variable names in the C++ fill routine have these meanings.

* P and Q use $r\min(k,V')$ and $s\min(l,U')$, with upper widths.
  This drops the optional layer savings. The four prices in the
  minimum f are exactly those multiplying $M$ in R4 (6).
  g and h are the opposite strip prices multiplying $M$ after
  adding P or Q. M uses $D(1-u_{\rm low})$.
* Use the six dead lowers $(1-2k)x,(1-k)x-kr,x-D-kr$
  and transposes, and zero. For the signed upper high minimize
  $U'V'+\beta x$ exactly on a cell by taking upper $y$, then
  the cheaper endpoint of $x$. This is the integer minimum of
  the lower $V'$ width and slope $\beta$ in each of the first
  four formulas. In the last two $\beta=1$. Retain also the
  three unsigned fixed bounds of R4 (6) on $E'$ using upper
  factors, lower subtracted widths and rounded retreats.
* E is the least available upper on $E'$ on scale $n^2S$.
  The fill rate uses the larger of the direct dead lower and
  $1-D-\max(U'V')-E'_{\rm upper}$. The implementation subtracts
  one extra integer unit in low to allow truncation toward zero.
  It uses $-a(1-a)d$ times that nonnegative dead lower.
* For the first internal rate multiply E by upper $\alpha^2 x$
  when nonnegative, lower when negative. Debit uses the lower
  product in $H$, the lower plateau price of the later clock
  against the upper price of the earlier one, and the decreasing
  priority tail at right endpoints as in R4 step 3. Transpose
  for the second rate.

Take $n$ equal radius steps and $F_0$ steps in the fill clock with
$u_j=1-(F_0-j)^2/F_0^2$. Multiply each upper rate by its actual
step width. On each edge maximize over **all** incident cells in
the transverse directions. Starting at zero propagate the largest
predecessor value plus its increment, without clipping negative
increments. This gives the node values on the grid. In each closed
cell the trilinear interpolant's three partial derivatives dominate
the three rates there because each is a convex combination of
parallel edge slopes. Tangential derivatives suffice on faces,
as each absolutely continuous coordinate has derivative zero
almost everywhere on each fixed level. The integral along any
history is therefore at most the terminal rational $\Psi$,
including simultaneous advances. The marked-law application and
vanishing finite normalization error are those of R4 (5).
With $z_-=a(1-a), z_+=A(1-A)$ the resulting upper is
$$
 U=F_{\rm up}(a)-(z_-d)^2/2+\max(z_-\Psi,z_+\Psi).
$$
The profile decreases on this interval. Use the directed series
upper of [R4](../round-4/light_checks/profile.py). Round the
profile and then the final upper up on scale $10^{15}$. All
other rounding is already inside the potential or the outward
intervals. No path-window error remains.

## Integer bounds

For all accepted calls $4\le n\le512$, $1\le F_0\le160$,
$k,l\in(0,1/2)$, $0\le d\le D\le.1$. The integer denominator is
$T=48n^4 G^3 S F_0^2$. Signed 64-bit arithmetic suffices for
ordinary indices, scaled masses and the pre-scaling debit sum.
For the latter, the two initial terms and at most $n$ tail terms
sum to less than $200 G^2n^3$. For a finite trim the price in
scale $S$ is at most $2nS$, and for strip at most $nS$ by the
integer ratio formula with positive denominator. Sums of sentinel
prices stay below $4\cdot10^{17}$. A finite price times the
maximum normalized remaining mass on scale $n^2$ is bounded by
$4n^3 S<10^{17}$. The capped retreats have scale at most $nS$,
all fixed lower or upper live formulas have absolute value
at most $4n^2S$, and the unscaled signed subtraction in low
is bounded by $2Gn^2S$. These fit signed 64 bits. The factors
forming a squared radical, products of prices by fill numerators,
products of retreats, scaled debits and rate increments use
signed 128 bits. Even $4nS F_0^2 G n^2$ and $S^2(513)^2$ fit.
After division by their scales, $|E|\le4$, the fill dead lower
is at most 6, and each internal debit is below 2 (bound the
plateau and right sums separately by their widths). Thus every
partial path and individual rate product has magnitude below
$20T<2^{125}$ in common integer units. The negative sentinel
is $-2^{125}$ and is never used as a predecessor. These bounds
also cover inputs on shared faces and the zero-omission branch.
