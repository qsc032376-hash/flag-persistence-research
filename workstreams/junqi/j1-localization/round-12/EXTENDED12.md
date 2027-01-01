# H62. Two all-order extensions on the same chronology

These are additional applications of [H62 §§1–4](PASSAGE12.md).
Both have the same ambient triangle-free, mass and cut hypotheses,
and use the same **strictly above** convention for tail membership.
Each five-entry tuple below is divided by the indicated $n$.
Its entries are the maximum relative omission, ordinary threshold,
probability limit above that threshold, second threshold and
probability limit above the second threshold. All inequalities
on probabilities and maxima are weak.

| Test | $n$ | Row | Column | $\rho$ | bound on $V_W$ |
|---|---:|---|---|---:|---:|
| U+ | 400 | 320,10,14,196,3 | 160,7,32,114,9 | .036 | .043724496281227 |
| W | 640 | 500,16,21,308,4 | 271,11,51,181,13 | .033 | .043685637963090 |

U+ permits a row tail of .035 instead of .0325 in U. W permits
column omissions up to $271/640>.42$ and uses tighter constraints
on other coordinates. The names in the table label tests, independent
of the notation $W$ for a prefix.

## Proof and reproduction

In each row use the U argument with **its own** $e_0$ and $\rho$.
Both have $k+k_0<1$, column maximum below $1/2$ and
$.5004 e_0 < .4996\rho$ on the row side. Consequently internal
originals and multiple demands on the same hole obey the same
bounds with $I_0=(.5004 e_0)^2/4$ and $H_0=.24007-I_0$.
The original crossing fraction lies in $[1-.0415,1-.0394]$.
The row-side internal edges contribute at most
$J=I_0(1/2-2H_0-I_0/2)$ after accounting for the variable part
with $\nu=1-\rho$. The fill rate uses $\lfloor415\nu\rfloor/10^4$.
There is no change to the conditional active-mass argument. Feed
the two column threshold integers in place of 114 and 9 in the
layer construction and its transpose. Every input threshold lies
on the grid, so equality uses the weaker height on the interval
ending at that threshold. There is no passage mask or reweighting.
For each cut the smaller side is first, and at a tie either
orientation may be chosen. This covers every suffix.

Use $F_0=n/4$, $S=10^7$ in H62 §4. The [integer replay](extended12.py)
specializes both independent recurrences. At 640 the radius arrays
use 640 cells and the upper initial integer square-root bracket
is $641 S$. The reverse reader checks its corrected square root
independently. The priority products bounded in H62 §4 and also
$9\cdot54\cdot5004^2\cdot640^3$ are below $2^{63}$.
Each finite height sum is at most $Sn^2$. Infinite price sentinels
are tested before multiplication by a variable remaining area.
The signed path bound of 20 denominators is now below $2^{125}$,
and no forbidden node is used. Both readers trap signed overflow.
Each printed rational includes the signed error enclosure of
the continuous path via incident-cell interpolation. Only the
final display ceiling adds an error of less than $10^{-15}$.

| Test | Smaller side | Upward bound |
|---|---|---:|
| U+ | rows | .043724272982343 |
| U+ | columns | .043724496281227 |
| W | rows | .043685211917353 |
| W | columns | .043685637963090 |

The [receipts](certificates/extended12.log) give the rational potential,
fee and unrounded total in each case. All four upper bounds lie
strictly below the [certified lower benchmark](../../e6-final/BENCHMARK.md).
No order choices made by a relaxation are used to assert realizability.

In [H63](FOCUS12.md), U+ covers all six boxes of III and W covers
all six of IV. The tilted V test in the original H62 table
and the independent H63 overlap result still have different domains.
An exclusion for a displayed family does not extend to an entire
Focus 2 signature.
