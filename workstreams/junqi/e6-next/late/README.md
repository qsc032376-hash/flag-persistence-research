# Continuous late-time bounds using just one cover variable

**Uniform upper.** For any triangle-free designated originals and
any order, the limiting post-insertion score is at most
$.045267823866514259$. In the entire focused rectangle
$$
 h\in[.24007,.24013],\qquad \sigma\in[.007576368,.007636368]
$$
it is at most $.045237348793137020$. This leaves a positive difference
above the biclique benchmark. We use no optimality, cut or stationarity
hypothesis. All steps refer to the same initial graph and the actual
inserted pairs. The two lists of internal events and unions of their
endpoints in the chart cut remain part of the state even when the
estimate reads just some of that state. In particular a window with
no insertion on one side cannot change that side's active set.

Use vertex mass $1/n$ and pair mass $1/n^2$. At time $T$ let
$\mu=1-2T$, and let $z$ be the **minimum** omission in the current
graph, including the diagonal. The omitted set of a minimizer covers
the live originals. This auxiliary cover is read off the current
labelled state. It is unrelated to the sets of internal event endpoints.
The [direct price proof](../STATIC.md), in particular (4)–(6), bounds
the current live mass by $(\mu-z)/K$. It treats both internal and
crossing marks in the cover and uses each vertex budget only once.

## Closed cover cells and rounding

Write $T(u),E(u)$ for the static time and mass in
[the same proof](../STATIC.md). Use the stronger prices on
$2\le u\le 8$, hence $0<z\le\mu\le.36$. In each global density slab
take $\delta$ equal to its upper endpoint in $1/4-h$. For focus
use $\delta=.00993$ and also the variance price at
$$
 h_0=.24007,\qquad v=h_0-4h_0^2-.007576368.
$$
Indeed the triangle-free identity gives
$\operatorname{Var}f=h-4h^2-\sigma\le v$ by monotonicity.
These limits suffice when finite inputs approach the boundaries.
At a fixed interior time take a subsequence of the actual $z_n$.
If $z_n\to0$ the cover gives live mass tending to zero. Otherwise
apply the continuous price formulas at the limit, taking the
density-defect upper, variance upper and density lower to their
required limits from the permissive side.

In a closed cover cell $[l,Z]$ of width $1/100000$, use first
$$
                 K\ge 2\sqrt{(1-Z)/Z}-2 .
$$
If $l>0$ use the additional lower argument
$$
 t_-=\min\left\{\tfrac12-Z/4-\delta/l,\
                \frac{4l^2(1-Z)}{\delta+4l^2}\right\}.
$$
The second fraction bounds the one in (5) below because
$4z^2/(\delta+4z^2)$ increases. For focus take its maximum with the
same construction using $2h_0-\sqrt{v(1/l-1)}$ as first entry
and $\sqrt{vZ/(1-Z)}/2$ in place of $\delta$ in the second entry.
If $t_-\ge\sqrt{Z(1-Z)}$, the price is at least
$F_Z(t_-)=t_-/Z+(1-Z)/t_--2$. Indeed $F_z$ increases above its
minimum argument $\sqrt{z(1-z)}$ and decreases in $z$ at fixed
positive argument. These tests are applied to all 36,000 cells.

The [checker](verify.py) uses integer scale $S=10^{10}$. All grid
degrees are exact, and $Z$ is divisible by 4 in these units. Downward
roots use the integer square root after flooring the radicand.
Upward roots add one, including before halving the cost and rounding
up. Both arguments and all price lower bounds are rounded down.
Round $1/K$ up to $\rho$ in these units. For each applicable cell
the live mass is at most
$$
                    \rho(\mu-l).
$$
Here $\mu\ge z\ge l$ for the actual cell. Extending **every** affine
line to the whole interval and taking the maximum $U(\mu)$ therefore
gives a valid convex, nondecreasing upper function. Inapplicable
lines need not be individually valid.

For evaluation, sort by slope and retain the largest intercept for
ties. If three consecutive lines with strictly increasing slopes
have successive intersection abscissas $x_{12}\ge x_{23}$, the
middle line lies below the maximum of the others everywhere. Remove
it and repeat at the top of the stack. The remaining intersections
increase. This proves the integer cross-product test and the
left-to-right evaluation rule in the checker. Querying $\mu$ rounded
up gives an upper at the exact endpoint.

## Continuous time and joint density cover

Use $u_j=2+j/40$ for $0\le j\le240$. As a function of $\mu=1-2T(u)$,
the static bound $E(u)$ has derivative $1/(2(u-1))$ by differentiation,
so it is convex. Use its tangent at the **parameter** midpoint of
each adjacent pair. Tangent minus $U$ is concave. Its minimum is at
least the smaller endpoint lower bound computed above, denoted $g$.
On this entire interval, the original static comparison can be
reduced by $g_+$. Subtract
$$
             g_+\,(\mu_j-\mu_{j+1})/2
$$
rounded down to units $10^{-18}$. The transcript lists all 240
debits, zeros included, in the indicated order, for every slab where
the calculation is used. No endpoint quadrature assumption occurs.

For a closed slab $1/4-h\in[d_0,d_1]$, use the integral of
$\min(T,1/4-d_0)$ through $T(u_0)$ with the **fixed** rational
anchor $1\le u_0<2$ in the script, then integrate the static mass.
This is the [per-row static formula](../../e6-final/envelope/README.md)
with density cap $1/4-d_0$. Use its Machin bound on $\pi$ and
20 alternating terms for the subtracted arctangent, then round
up at $10^{-18}$. The late debits all start at $T(2)$ or later.
Thus they reduce exactly the static part, with no overlap. In the
last slab $[.016,.25]$ keep the static integral without any debit.
The fixed closed intervals in the [log](replay.log) cover all
densities. Their largest result is on $[.0129,.0130]$.
The focus test instead uses exactly $[.00987,.00993]$ with its own
variance hypothesis. The limiting passage for the integrated score
is the slot argument in [the price proof](../STATIC.md).
Window and arithmetic errors beyond the tabulated uppers are zero.

For a chart row use only intersecting slabs. When its older static
density integral is smaller than the pre-debit comparison, one can
use that integral before the *same* late debit since its anchor
is also at most 2. Other chronological estimates enter only by
taking the smaller of already valid complete upper bounds. In
particular no debit from the old late-time proof is added here.

Reproduce with Python 3.10 or later and its standard library.

~~~sh
python3 -BS verify.py >actual.log
diff -u replay.log actual.log
~~~
