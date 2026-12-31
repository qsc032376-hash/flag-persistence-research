# Round VII results · J1 remains open

We use unordered pair measure $dx\,dy/2$ and a single original
graph. The prefix has mass $h$ and the suffix mass $S=1/2-h$.
In a deterministic presentation $D$ is the maximal original
death time in suffix units. The designated score is
$q=h^2/2+\int_W D_g\,dg$. Write $V_W$ for its optimized envelope
over all legal suffixes, $C$ for the unrestricted supremum and
$B_*$ for the best complete bipartition. We use the rational
lower $B_- = .04372729422144104836$ from the
[benchmark](../../e6-final/BENCHMARK.md).

CLOSED-ALL below means strict exclusion below $B_*$ for the stated
prefix domain and every suffix. CLOSED-GLOBAL excludes attainment
of $C$. The second conclusion alone gives no strict comparison
with $B_*$. Claims about trial ranks are marked separately.
The [ledger](TASK_LEDGER.csv) records the unresolved part of each task.

## H38 · Exchanges, secondary optima and a necessary condition

At a joint optimum, prices $p$ and original ranks $r$ obey
$r_{ij}\le\max(p_{ik},p_{jk})$. Give the obligation of each
triple to any eligible leg. The optimal descending death order
minimizes the area under the curve of newly required events
for **every** such assignment.

[The exchange theorem](RANK7.md) shows that any set minimizing
the cost of its new events minus a multiple of its mass can be
moved stably to the front of its window. The score is preserved
after repricing. The derivative of the lower convex envelope of
the window coverage curve prices every subset of originals
simultaneously. Weighted Hall inequalities hold even for singular
incidence on pairs sharing a vertex. At a joint optimum one can
minimize advance and then maximize loss within that minimum.
A six-vertex path admits a neutral move reducing advance from
18 to 17 in finite units. [A second test](TERMINAL7.md) finds
a cheaper block move missed by all adjacent swaps on a trial order.

[Forward balance](RIGHT7.md) removes the imbalance allowance of
the earlier singular-time test. At almost every death time for
the **full** death measure, every specified event family's upper
forward proportion is bounded by its conditional availability
of arbitrarily near witnesses. On a properly colored terminal
segment this gives
$$
 \Pr(\text{no single-leg type}\mid t)+
 \operatorname{osc}_{+}(\text{internal event fraction at }t)
 \le\Pr(\text{both single-leg types}\mid t).
$$
Different families have to be fixed before taking exceptional
null sets. The result is one-sided in time.

## H34 · Joint prices and the limits of the ranked comparator

[The pricing theorem](CAPACITY7.md) combines original deadlines,
event loads of at most one and loss credits. For two complete
twin classes with arbitrary compatible exterior, it gives
$\Gamma-L_r^{\rm all}<J(D_*)$ at every rank on two explicit
bands, with margins over $10^{-8}$ and $.000006$ respectively.
They include connected nonbipartite examples. These are
CLOSED-ALL with the [ranked bound](../round-6/SHARP_RANKED.md).

In contrast, for incomplete proper splits with minimum degree
at least $.36$, $0<D\le .004$ and $|a-\alpha_*|\le D^{3/4}$,
**every** minimizing rank violates that sufficient test.
This is a counterexample to dropping the global hypothesis.
It can coexist with a strict all-order score gap by H35.

[Simultaneous block promotion](BLOCK7.md) prices conflicts by
one weighted bipartite cover, including internal and exterior
originals. It gives a CLOSED-GLOBAL family with $C-V_W>.000017$.
Separately the Hessian forces both original and complementary
masks at global attainment to be countable unions of
monochromatic rectangles modulo null sets.

## H35 · Exact proper-split optimum in a concentrated regime

Use a proper split $a\le b$, total holes $D$ and decreasing
relative omission profile $m$ on the larger side. Use relative
row and column caps either $(.10,.10)$ for $a\in[.42,.45]$
or $(.015,.225)$ for $a\in[.43,.44]$.
[The profile theorem](HOLES7.md) gives CLOSED-ALL for $D>0$.
With column support at most $2/5$ of that side,
$$
 V_W=F(a)-D^2/2-\frac{ab^3}{2}\int_0^1 u^2m(u)\,du.
$$
Every optimizing order fills all holes first up to null sets.
For binary prefixes the internal Hall deficiency vanishes
at every optimizing rank. A near-optimal trial rank can still
violate the bare Hall target, as shown in §5 of the proof.

## H36 · What an odd cycle must lose

[The common-cut theorem](ODD7.md) gives a single measurable
bipartition for a terminal set of originals at global attainment.
For $h\ge.24007$ it covers the last .0328 of original mass,
including all three Focus density bands. The [cycle tests](ODD7_CYCLES.md)
exclude cycles of lengths 5, 7, 9 on the last .018, .0075,
.001 respectively at every density. The residual fixed-rank
price problem is bipartite after fixing feasible early prices.
The [exchange test](TERMINAL7.md) also gives a bipartite
calculation for any proposed subset move on that same tail.
Neither test forces earlier originals to respect the terminal cut.

## H37 · Focus 2

[Four tail tests](FOCUS7.md) give $C-V_W>10^{-10}$ on their
closed domains. In particular, for $p\le.501$ the remaining
global candidates require both $|\{f<.430\}|>.030$ and
$|\{f<.416\}|>.024$. The latter population is nested in the
former. On the entire chart $|\{f<.440\}|>.014$ is necessary.

Five CLOSED-ALL profiles include [three directional tests](STOP7.md)
at .40 and .04 retained caps. These bound **all** suitable
attachments, with no independence assumption on the deletion.
Of [sixteen constructed prefixes](FOCUS7_WITNESSES.md), twelve
are excluded for every suffix, including all four .037 examples.
The .0344 correlated family realizes each of H0L, H1L, L0L and
L1L after the H37 tests. These examples provide no lower bound
near $B_*$. No Focus row is declared closed. No E6 or outer-box
inventory was reclassified this round.
