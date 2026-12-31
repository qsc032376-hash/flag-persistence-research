# H21 · Uniform exclusion of the entire five-class construction

**Theorem.** Every triangle-free designated prefix limit with the
five biregular class data in [M11](FIVE_CLASS_CORE_BUDGET.md) satisfies
$$
 \boxed{V_W\le .04362466731252869314<B_*.}
$$
This includes the fixed cyclic bands, every measurable binary realization
of the specified block degrees and weighted bands with those same
marginals. No independence of the bands is used. More generally use
any cut of masses $a\le b=1-a$ with relative mean cross omission
$\kappa$. On the two sides use probability measure separately.
Require maximum relative omissions $k,l$ and, except on fractions
at most $e_A,e_B$, smaller caps $k_0,l_0$. The following inputs
are **closed**. Each of the last six cap parameters is given as
an integer divided by $n$, the radius grid size.

| Profile | $n$ | fill steps | $10^4 a$ | $10^4\kappa$ | $nk,nl$ | $nk_0,nl_0$ | $ne_A,ne_B$ | upper |
|---|---:|---:|---|---|---|---|---|---|
| N | 200 | 48 | 4699–4701 | 361–362 | 65,73 | 5,5 | 10,9 | .04368969057237550360 |
| B | 384 | 84 | 4687–4750 | 357–378 | 124,140 | 9,9 | 19,17 | .04369432627308862264 |
| T | 384 | 84 | 4700 | 361–362 | 124,140 | 9,9 | 19,17 | .04362466731252869314 |

**T additionally requires $D=ab\kappa=.009$.** All scores are upper
bounds for arbitrary chronological suffixes. Finite integral cuts have
the same bounds for $q_N-h/(2N^2)$. The limit statements apply also
to sequences converging to a qualifying kernel without exact finite
caps, by marked compactness. These are designated lifetime results.

## Proof

The full original degrees in the prescribed order of classes are
$$
 53/100,\quad 9/25,\quad 2836/5475,\quad 3/10,\quad 467/1016 .
$$
Thus $a=.47,\ b=.53,\ D=.009,\ h=.2401$,
$\sigma=h-\int f^2=423356591/55626000000$.
The fractions of missing pairs touching $X$ or $Y$ sum without
overlap to $187/225$. The six profile parameters can be taken to be
$$
 17/53,\quad17/47,\quad263/11607,\quad263/11938,\quad11/235,\quad11/265.
$$
They satisfy T, and also N and B. In particular both high tails
are allowed at the same time.

For a general input use [the layered strip bound](BILATERAL_CONCENTRATION.md)
and [the signed clock comparison](SEVEN_REGION_CLOCKS.md).
Those proofs reduce the continuous supremum to a finite sum of
directed inequalities on the full three-dimensional grid. Let $P$
be the terminal potential in [the transcript](five_class_certificate.log).
Put $z_\pm=a_\pm(1-a_\pm)$ and $D_-=z_-\kappa_-$, or $.009$ for T.
Since $F$ decreases to the right of the [unique maximizing split](../../BIPARTITE_OPTIMUM.md),
the final upper is
$$
 F(a_-)-D_-^2/2+\max(z_-P,z_+P).
$$
[The profile check](light_checks/profile.py) verifies the rounded
series inputs independently. [The integer replay](five_class_certificate.py)
checks the ceiling at scale $10^{20}$ in each row and subtracts
from $.04372729422144104836<B_*$. In particular the margin in T
is at least $.00010262690891235522$. All window and rounding costs
are included. The grid upper applies even when no one order achieves
the separate cell maxima. This proves the table and the theorem.

See [the cut ball](FIVE_CLASS_NEIGHBORHOOD.md) for an explicit
nonbipartite extension, and [the other five routes](FIVE_CLASS_DECOMPOSITION.md)
for the scope of the alternative estimates.
