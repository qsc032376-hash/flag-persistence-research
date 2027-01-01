# H55. Rigidity of a balanced Hall block

Equality in [H52 (10)](../round-10/EXCHANGE10_TERMINAL.md)
with equal color masses leaves the total color test silent. We use
the two separate moves, and a restriction on the **common requests**
of these moves. In particular under a chain condition the optimizing
prices are quantitatively isolated even against changes of both
parities. All pressure inequalities below assume unrestricted
attainment of the old guaranteed score. The geometric obstruction
itself needs only feasibility.

## 1. Window and common requests

Use [the full clock](DUAL11.md) and $0\le u<v\le h$ with **all**
originals of rank in $(u,v)$ crossing $A|B$, modulo null sets.
Freeze original legs, events with $p$ outside $[u,v]$, and optionally
events on either endpoint. For a mutable event $e$ use lower floor
$l_e$ equal to the maximum of $u$ and the essential supremum of
window ranks whose other leg is frozen at or below $u$. All
mutable prices stay in $[l_e,v]$. Ranks outside this open window
cannot be harmed, up to null sets by uniformity. This includes
a terminal window when [H36](../round-7/ODD7.md) applies. No
assumption is made about the colors of earlier originals.

Take any internal paid source $X$ in the slots $l_e<s<p_e$.
Let $m,n$ be its volumes on $AA,BB$, respectively. Let $Y_A,Y_B$
be the positive-density supports on unpaid mutable crossing slots
$p_f<t<v$ of requests from the two parts. Use the conflict law
of [§1](DUAL11.md) restricted to window triples with mutable legs,
$s,t<r_g$. Put
$$
 O=|Y_A\cap Y_B|,\qquad L=|Y_A\cup Y_B|-m-n .
$$
We have
$$
 \boxed{ L\ \ge\ \max\{(m-n)^2/3,\ (m^2+n^2)/3-O\}. }         \tag{9}
$$
Indeed apply H52 (10) once to the union, and separately to each
part, subtracting **the actual overlap** from the latter sum.
These are alternative lower bounds. They use different comparison
orders. The pressure on a one-color move is the square of its
volume divided by three because one side contributes $\pm1$
per successful new comparison to $k_A-2$, while a crossing
compensator contributes zero.

In particular neutrality $L=0$, $m+n>0$ requires $m=n$ and
$O\ge(m+n)^2/6$. For $L\le\epsilon$ the imbalance is at most
$\sqrt{3\epsilon}$ and $O\ge(m+n)^2/6-\epsilon$. At neutrality
the source is a.e. a union of top intervals $(x_e,p_e)$, since
top expansion from its fiberwise essential infimum leaves all
requests unchanged and cannot create a negative loss. At loss
$L$ the excess volume of this expansion is at most $L$.

## 2. A forced second missing diagonal

Take the top expansion and lower **both** parts to $x_e$.
Raise the holes by the union of requests to their essential
upper endpoints. Call this feasible price $p'$ as in H52.
For a.e. common requested slot $f=kj$, $k\in A,j\in B$, $t>p_f$,
there are positive measures of labels $i\in A$ and $\ell\in B$
such that
$$
 ij,\ k\ell\text{ are window originals},\qquad
 \alpha=r_{ij}>t,\quad\beta=r_{k\ell}>t,\qquad
 p'_{ki}<\alpha,\quad p'_{j\ell}<\beta ,
$$
where $ki,j\ell$ are the respective lowered internal events.
Each fiber assertion follows by integrating the positive source
length below the corresponding deadline. The two choices may
be combined in product measure conditional on $k,j,t$.
For a.e. such choice
$$
                i\ell\text{ is a hole},\qquad
                p'_{i\ell}\ge\max(\alpha,\beta).               \tag{10}
$$
If $\alpha\ge\beta$ apply the constraint for $ij$ through $\ell$.
Otherwise apply the constraint for $k\ell$ through $i$.
Since an original has price zero, (10) follows also at equality.
Use Fubini in the four labels to discard null failures. Thus both
cross diagonals are missing, both internal pairs are events and
the induced originals are exactly two disjoint edges. The other
hole can have been raised by this same switch. One cannot simply
require its **old** price to be high.

For each mutable crossing hole $f=kj$ let $T_f$ be the essential
supremum of $\min(\alpha,\beta)$ over these rectangles requiring
only window originals $ij,k\ell$, mutable internal legs and the
opposite hole $i\ell$ (possibly frozen), with empty value $u$. In particular
$$
 O\le\int_{f\ {\rm mutable\ crossing}}(T_f-p_f)_+\,df.         \tag{11}
$$
This bound depends only on the old state. It counts each receiving
slot once. It uses no lower bound on witness densities and remains
valid for singular continuous chronological deaths. Equations
(9)–(11) test neutral and nearly neutral blocks even where the
uniform color derivative vanishes.

## 3. The reverse direction and stability

Call a window **chain admissible** here if the rectangles in (11)
have zero four-label measure. This holds in particular for nested
crossed neighborhoods (a Ferrers support), by the absence of induced
crossed pairs of disjoint edges. For a full proper cut this last
absence is equivalent to a.e. pairwise inclusion-comparability of
row neighborhoods by integrating the product of the two directional
differences.

In such a window any top move lowering internal mass $x=m+n$
costs at least $x^2/6$. The same bound holds lowering crossing
mass $x$. To see the latter, a lowered crossing contact $kj$
that requests unpaid internal slots on **both** colors has positive
incident fibers with $p_{ki}<\alpha,\ p_{j\ell}<\beta$ and the
same two window originals. Apply (10) to the **old** prices.
Thus up to null sets lowered crossing contacts can be partitioned
by which single color they request, assigning empty requests
arbitrarily. The two partial moves have disjoint costs $y_A,y_B$
of internal raises and savings $x_A,x_B$. The H52 root test gives
$y_i-x_i\ge y_i^2/3$ separately, because the changed crossing
sources have zero color pressure, and each requested internal
slot has the same nonzero sign in its group. Hence the sum is at
least $(y_A+y_B)^2/6\ge x^2/6$.

More generally, change the prices to **any** feasible $p'$ in
the same window with all frozen events fixed. Write
$L=\int_E(p'_e-p_e)\,de$. The prices taking the lesser internal
and greater crossing coordinates, and vice versa, are both
feasible. In a two-mutable-leg constraint the smaller leg has the
opposite leg from its own feasible solution or a higher one.
Frozen-leg floors are preserved. The two directional losses
$L_i$ add to $L$, and their absolute movements add to
$\|p'-p\|_1$. Each change may raise more than requested but
costs at least the minimal move with the same lowerings. Thus
$x_i\le\sqrt{6L_i}$ for each lowering volume, and
$$
            \boxed{\|p'-p\|_1\le L+2\sqrt{12L}.}              \tag{12}
$$
In particular at a globally attaining rank on a proper chain
support there is only one optimal price a.e. This is conditional
uniqueness at a fixed rank. It does not classify optimal ranks
or force completeness of a chain graph.

## 4. Localization and a quantitative perturbation

Take any finite measurable partition into cells between which
there are no window originals. A conflict preserves the unordered
cell pair of its two event legs. Thus all losses in (9) split into
nonnegative cell-pair losses $L_{ij}$. If total loss is zero each
cell pair is neutral, and in general
$\sum_{i\le j}(m_{ij}-n_{ij})^2\le3L$.
For distinct cells flip the cut colors on one of them. The same
move restricted to that pair now lowers crossing slots and raises
internal slots. Therefore the two **originally crossing** request
volumes in the two orientations of that cell pair differ by
at most $\sqrt{3L_{ij}}$. Here take top sources, or use the
expanded move with its smaller loss. In a neutral off-diagonal
cell pair all four volumes (two source colors and two request
orientations) agree.

There is also robustness to dropping window deadlines. Suppose
one can discard a measurable set of window originals of mass
$\gamma$ so that no rectangles of §2 remain in positive measure
using two retained originals. Keep the old floors and the old
definition of a hole. For an internal top source of volume $x$
one then has
$$
            L\ \ge\ (x-\!2\gamma S)_+^2/6-2\gamma S.         \tag{13}
$$
For each color separately make only the requests from retained
originals. Both partial changes, and their union, protect all
retained deadlines, so the rectangle argument using the union
still makes the two request sets disjoint. To apply H52 to each
partial trial, forget **all** suffix successes on discarded
originals. The remaining credits are guaranteed by sorting
prices, also after vertex reweighting. The prefix is unchanged.
Equivalently set just the discarded protection ranks to zero
in this trial. Relative to the formal change counting all
originals with their old ranks this deletes at most $\gamma S$
comparisons, each of absolute color weight at most one. H52 (3)
uses only such guaranteed nonnegative credits, the old stationary
derivative and the bounded indicator difference. Thus for each
part $i$ with volume $x_i$ and reduced request volume $y_i$,
$y_i-x_i+\gamma S\ge(x_i-\gamma S)_+^2/3$.
Sum, use convexity and compare the reduced union with the full
one to obtain (13). The two allowances reflect two alternative
trials, with no inferred double payment in a single order.

## Limitations

A [uniform density version](DENSITY11.md) converts (10) into a
four-label measure obstruction even on thin witness fibers.
The rectangle obstruction is necessary. Dense rectangles alone
do not guarantee a compatible exchange, and very small positive
witness fibers may support many slots. Neutrality has not been
excluded in the general positive-rectangle case. The connected
[Hall counterexample](../round-8/HOLES8_BOUNDARY.md) and the
[sparse double-witness example](../round-8/DOUBLE8_EXAMPLE.md)
remain in force. These are unrestricted-attainment tests and
give no uniform pressure at arbitrary fixed-prefix optima.
[The discrete checks](neutral11.py) exercise both orientations,
including configurations where a compensating hole itself moves.
