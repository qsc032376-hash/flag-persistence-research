# All three Focus rows · An upper on the entire remainder

Without any profile or tail restriction, for
$.24007\le h\le.24013$ and $\sigma\ge.007576368$,
$$
 q_N-h/(2N^2)\le .044925594230780495 .
$$
This also bounds the limiting designated envelope, improving the
[archived bound](../../e6-chain/ledger.csv) $.044946420793777187$.
The new upper remains above $B_*$.

Combine [M20's stronger late price](DEGREE_HISTORY.md) and
[Levels §§1–7](../../e6-chain/levels/README.md) on **different**
rows of the reverse death-rank array. Use $n=100000$ bins, $S=10^{13}$.
Use both lower bounds for the cover in Levels (2), including the one
with $V\le h_- -4h_-^2-.007576368$. For $i h_+/n\le .03$, $i>0$,
use M20 (3) on every column, with exactly its upward $k_i,\ell_i$.
For all other $i>0$ use Levels (3) with zero late-price parameters
and $c_{ij}=3/4$ on $j\le b_i$, one otherwise. The integer $b_i$ is
the original threshold returned by Levels at the upper density. Its
monotonicity, $0\le b_i\le i$ and zero values on late rows are checked.

For clarity, the ordinary change to the unmodified edge price is
$(1-c_{ij})(1-w/z)$, covered when positive by the smaller endpoint
surplus of Levels §3. The ordinary support proof there requires only
$\sqrt{c_{ij}}\ge3/4$ and $\sqrt{c_{ij}}a_j\ge2/7$. The checker
uses the squared inequalities, in addition to $a_j\ge1/3$ and the
late reference bounds of M20. The stronger late price changes the
references. The old $5/8$ threshold coefficient with this new reference
construction failed the sufficient lower-reference check. It is not
used here. With $3/4$ the column slope cancellation is unchanged,
since $c_{ij}$ is nonincreasing down each column and
$Z_i(1-Z_i-k_i)$ is nondecreasing by the checked late range followed
by $k_i=0$. Levels (5) gives the exact zero sum on each column.
The same original pair is followed through its entire column.

[focused_history.py](focused_history.py) uses the Levels denominator
$8Sn10^6$. Replace every factor $3$ from $8(1-c_{ij})$ by $2$,
so the denominator sum for the square of reference degree $a_j$
is $8\sum_{i\ge j}1/Z_i-2\sum_{b_i\ge j}1/Z_i$ in these units.
The reciprocal-sum error is at most $8(n-j)$ integer units. Round
the $a_j$ down and check the upper by adding two units. Use M20's
late intercept and slope contributions $8(1.44i)$ and $8(4i)$.
All other rounding, chord and quadratic maximization steps are
Levels (8)–(9). The output in [the Focus replay](focus2_coverage.log)
records the endpoint sums and the ceiling in units $10^{-18}$.
As in M20, limits at closed faces are valid by vanishing perturbation
of the floors and prices followed by marked realization. This is a
bound for every chronological suffix, independent of the earlier
profile penalties.
