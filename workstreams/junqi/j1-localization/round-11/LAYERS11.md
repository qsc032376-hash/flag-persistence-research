# H57 · Bilateral removal from nested degree counts

A triangle-free prefix with a near-balanced independent side
can have very irregular crossing degrees on the other side.
The following **CLOSED-GLOBAL** test constructs the retained
split from full degrees, an internal edge budget and the
second moment. It imposes no individual crossing cap at the
input. The result is partial for general Focus 2.
[Matched examples](LAYERS11_EXAMPLES.md) show a limitation even
with exact first and second moments on both sides.

## Inputs and theorem

Use unordered pair mass and whole-space vertex mass on a common
atomless presentation of a triangle-free designated graphon. Put
$f=\deg W$, $h=\int f/2$, $\sigma=h-\int f^2$. Write $V_W$ for
the supremal asymptotic designated score at $W$ and $C$ for the
unrestricted supremum. Suppose
$$
 h\ge .24007,\quad f\le .501\ \text{a.e.},\qquad
 A\sqcup B,\quad a=|A|,\quad b=|B|\in[.499,.501],
 \qquad B\ \text{independent}.
$$
In particular one may use the actual independent neighborhood of
a maximum-degree pivot with degree in this interval. On the
canonical chart preserve the original orientation. Define
$I=h-\int_B f$ (the unordered original mass in $A$) and
$\theta=.490$.

Choose finitely many positive masses $x_i$ with increasing
thresholds $\xi_i\in[0,.28]$ and similarly $y_j$ with increasing
thresholds $\eta_j\in[.341,\theta]$. Allow an empty second list.
The required information is
$$
\begin{aligned}
 |\{v\in A:f(v)\le\xi_i\}|&\ge \sum_{r\le i}x_r,\\
 |\{v\in B:f(v)\le\eta_j\}|&\ge \sum_{s\le j}y_s,\\
 x=\sum_i x_i&\ge .0135,\qquad \sum_i x_i(.460-\xi_i)\ge .00331 .
\end{aligned}                                                   \tag{1}
$$

Define the unallocated squared deviation and the tagged shortfall by
$$
 T=h-\sigma-4h\theta+\theta^2
   -\sum_i x_i(\theta-\xi_i)^2-\sum_j y_j(\theta-\eta_j)^2,\qquad
 J_0=\sum_i x_i(.20-\xi_i)_+.
$$
**Theorem.** In addition to (1), assume
$$
 x+T/.0009+I/.4485\le .025,\qquad
 I+J_0+T/.42\le .0008 .                                      \tag{2}
$$
Then
$$
                         C-V_W>2\cdot 10^{-8}.                 \tag{3}
$$
All cutoffs are inclusive. There is no inference here from a
strict global gap to a score below the biclique benchmark.
The input may have internal originals in $A$.

### One budget for both tails

Tag disjoint sets of the specified masses $x_i$ and $y_j$ on
their respective sides by taking the lowest threshold first
and successively selecting unused mass below or at each threshold.
The nested counts permit each choice, including splitting atoms.
Let $X$ be the union of the tags in $A$. Write
$$
 o=|\{v\in A\setminus X:f(v)<.460\}|
   +|\{v\in B:f(v)<.338\}|,\qquad J=\int_A(.20-f)_+ .
$$
Then
$$
                 .0009o+.42(J-J_0)_+\le T.                    \tag{4}
$$

Indeed $T$ integrates $(\theta-f)^2$, less the squared baseline
only on each tag. Each remainder is nonnegative. On untagged
$A$ a point counted in $o$ consumes at least $.030^2$, with at
least $.42(.20-f)_+$ still available since for $f=.20-w$,
$w>0$, one has $(.29+w)^2-.0009\ge .42w$.
On tagged $A$ the remainder is at least
$2(.490-.28)(\xi_i-f)$, covering $.42$ times the excess of
the actual shortfall over $(.20-\xi_i)_+$. On $B$, even if
a vertex counted in $o$ has a tag, it costs at least
$(.490-.338)^2-(.490-.341)^2=.000903$. These are disjoint
allocations.

Thus one may instead use **observed tails**. It suffices that
$X\subset A$ has $x=|X|\ge .0135$, $\int_X(.460-f)\ge .00331$,
$x+o+I/.4485\le .025$ and $I+J\le .0008$. The rest of the
argument only uses these conditions. If internal mass is not
known exactly, both tests remain valid with an upper bound for $I$.

### Producing an independent retained core

Initially delete $X$ and the two tails of total mass $o$.
Write $B_0$ for the remaining columns. At most
$m=.025-.0135=.0115$ of the columns were removed. Let $Z$
be the remaining rows with zero degree into $B_0$. Every such
row has degree at least $.460-m=.4485$ into the **original** $A$.
Consequently pairs in $Z$ share neighbors of positive measure
in $A$. Hence $Z$ is independent and $I\ge .4485|Z|$. Delete
$Z$ too. Write $S$ for the remaining rows, $E$ for the union of
all deletions, $e=|E|\le .025$ and $c=1-e$.

Each row in $S$ has positive incidence with some columns of
degree at least $.338$, entirely into $A$. Triangle-freeness
forces its internal degree into $A$ to be at most $a-.338$.
It has degree at least $.460-m-.501+.338=.2855$ into $B_0$,
so pairs in $S$ share column neighbors of positive measure.
Thus $S$ is independent. These statements apply up to null sets.
For a positive edge its two neighborhoods are disjoint almost
everywhere by the zero triangle integral. Fubini gives this
property at almost every incident edge of almost every label,
without selecting a pointwise maximum or a first witness.

Since $|E\cap A|-|E\cap B|\ge 2(.0135)-.025=.002\ge a-b$,
the smaller retained side may be taken as $S$. Its normalized
aspect $\alpha=|S|/c$ satisfies
$\alpha\ge(.499-.025)/.975>.486$.

### Controlling omitted neighbors through internal partners

Let $P$ be the labels in $A$ with positive incidence to $S$.
As $S$ is independent, $P\subset E\cap A$ up to null sets.
Write $p=|P|\le .025$. Each retained row has internal degree
at most $p$ into $A$, hence degree at least $.460-p$ into $B$.
Thus each label in $P$ has degree into $B$ at most $b-.460+p$,
by disjointness at its edges to $S$. Write $d_A$ for degree
into $A$, and $I_P$ for unordered internal mass of $P$. Then
$$
 (.159-p)p-J\le \int_P d_A\le I+I_P\le I+p^2/4.
$$
Here $.159=.20-.501+.460$. Only pairs internal to $P$ can
be counted twice, and weighted Mantel bounds those pairs. Thus
$p(.159-1.25p)\le I+J\le .0008$. The left side increases on
$[0,.025]$ and exceeds $.0008$ at $.0053$, giving $p<.0053$.
In particular the relative omission caps on $S$ and $B_0$ are
at most
$$
 \frac{.501-.460+.0053}{.499-.0115}<.095,\qquad
 \frac{a-.338}{a-|E\cap A|}\le\frac{.501-.338}{.501-.025}<.3425.
$$
The first bound uses the entire original column omission count,
the second the entire original row omission count at each column.

For the mean omission, use actual retained mass. If $H$ denotes
the retained original mass, then
$$
\begin{aligned}
 H&= h-\int_E f+I_E \ge .24007+T_0-.460e,\\
 T_0&=.00331-(.501-.460)\,.0008/.4485 .
\end{aligned}
$$
Here $I_E$ is unordered internal mass of $E$. The bound uses
the savings on $X$, degree at most $.460$ on the two other
tails and at most $.501$ on $Z$. The quotient
$(.24007+T_0-.460e)/(1-e)^2$ increases up to $.025$ since
$2(.24007+T_0)>.460(1+.025)$. As $e\ge.0135$,
$$
 0\le\kappa=1-\frac{H}{c^2\alpha(1-\alpha)}
 \le 1-4\frac{.24007+T_0-.460(.0135)}{(1-.0135)^2}
 =\frac{88963673}{3491777913}<.0255.
$$
Equivalently, in computing the retained hole mass, subtract
the holes incident to deleted columns and then the holes from
deleted rows to $B_0$. Holes between two deleted labels occur
only in the first subtraction. No sum of the two cap estimates
is credited as a saving.

### An asymmetric retained cut test

This step is independently reusable. It requires only
$h\ge.24007$, $0\le e\le.025$ and a retained cut with
$\alpha\in[.486,.50]$, relative caps $(.095,.3425)$ in that
order and $\kappa\in[0,.0255]$. The retained graph is proper
by the two caps below $1/2$ and triangle-freeness.

Use the chronological inequality of [H53](../round-10/FOCUS10_CLOCK.md)
with no demotion, no discount and both exceptional fractions one.
Only its general proper-clock argument is needed. The three
profile-specific fees and aspect boxes there are unused. Put
$z=\alpha(1-\alpha)$ and use the two installed internal radii
of the normalized retained order. For unfilled crossing mass
$M$ divided by $z$, take the [absolute clock](../round-9/TAIL9.md)
$u=1-M/.0255$. Prepend the interval from zero to $1-\kappa/.0255$
at zero radii with no dead mass. This includes the complete cut
$\kappa=0$. The fill rate inside the outer factor $z$ is
$-z(.0255)W_d$ for relative dead mass $W_d$. Both strip bounds
use the same history. Installed labels stay fixed on idle clocks.
The [incident-cell comparison](../round-7/FOCUS7_CLOCK.md) takes
all incident upper slopes, with signed rates, and integrates
the trilinear interpolant along the path. No strict increase of
each clock or absolute continuity of the death measure is needed.
As in [R4 (5)](../round-4/SEVEN_REGION_CLOCKS.md), marked limits
keep all labels and the retained cut on a common pullback.

The exact [reader](layers11.py) supplies H53 with
$(400,100,38,137,4860,5000,0,255,38,137,400,400,255)$,
in the [input convention of H53](../round-10/FOCUS10_CLOCK.md#reproducible-inequalities).
Here the mean upper and fill multiplier are both $255/10^4$.
There is no extra layer triggered at cap $3/4$. The signed
[integer bounds](../round-7/FOCUS7_CLOCK.md#integer-bounds) apply.
The extra strip numerator is bounded by
$400\cdot10^7\cdot255\cdot400^2\cdot100^2<10^{22}$ in signed
128 bits. Forward and reverse propagations with overflow traps
agree, with additional Python checks on grids of sizes 20 and 40.
The [result](certificates/layers11.log) is
$$
 \Psi=\frac{20119697093459204620343}{12000000000000000000000000},
 \qquad
 U=\left\lceil F_{\rm up}(.486)+
 \max(.486\cdot.514\Psi,\Psi/4)\right\rceil_{10^{-15}}
 =.043524937303941 .
$$
Here the ceiling rounds upward to a multiple of $10^{-15}$.
The profile decreases on the aspect interval. The omitted
quadratic baseline correction is nonpositive. Thus $U$ bounds
all normalized retained scores.

Finally apply [H49's reweighting argument](../round-10/BILATERAL10.md)
once on $E$ with $v=1.001$. Write $B_- = .04372729422144104836$
for the [lower benchmark](../../e6-final/BENCHMARK.md).
Raise conservative prefix death tags to at least the prefix
endpoint, feasible by triangle-freeness. For score $q$ compare
the numerator of the reweighted order against $v q$.
Comparisons with no deleted labels lose at most $(v-1)c^4U$
in total on ignoring exterior witnesses. Those with at least two
deleted labels include all prefix comparisons between originals
incident to $E$, of mass at least $P_0^2/2$ with
$P_0=(.24007-c^2/4)_+$ by Mantel. Their multiplier is at least
$v^2$. These are disjoint terms on the same marked order.
Thus
$$
 C-q\ge g(e)=
 \frac{[v-(1+(v-1)e)^4]B_--(v-1)c^4 U}{v}
 +(v-1)P_0^2/2 .
$$
The coefficient of $C$ before lower substitution is positive.
Since $U<B_-$, the derivative of the fraction is at most
$-4(v-1)B_-(1-c^3)/v$. The other derivative is at most
$(v-1)e/4$ because $P_0\le e/2$, $P_0'\le1/2$ a.e.
Now $1-c^3\ge (3-3\cdot.025)e$ and
$4B_-(3-3\cdot.025)/v>1/4$. Hence
$$
 g(e)\ge g(.025)
 =\frac{17130932784249396607405170701}{704000000000000000000000000000000000}
 >2\cdot10^{-8}.
$$
Taking the supremum proves (3). This argument compares
asymptotic designated scores and uses the marked sampling
transfer of [R5](../round-5/UNIFORM_DELETION.md). No fixed-prefix
Betti extension bound is used or implied.
