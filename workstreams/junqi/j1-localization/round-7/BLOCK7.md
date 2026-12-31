# H34 · A weighted matching for simultaneous changes of the prefix

We compare to the unrestricted optimum $C$. This note gives
**CLOSED-GLOBAL** tests on the input prefix with a quantitative
gap. In particular, the tests do not require that the original
prefix admit a proper split. The argument also gives an all-order
upper whenever the changed prefix has an independent upper bound.

## 1. Pricing only actual obstructions

Use a binary triangle-free prefix $W$ and its actual attaining
presentation as in [H38](RANK7.md). In suffix time units let $b=0$
on originals and let $D_g$ be the maximal death tag of $g$.
Write $\ell(t)$ for the mass alive, $h$ for original mass,
$S=1/2-h$ for suffix mass. The argument below works also on a
trial history with the same conventions and no deaths at time zero.
All pair masses are unordered.

Take arbitrary disjoint vertex sets $A,B$, let $K$ be their
complement, and choose any holes $P\subset (A\times B)\setminus W$
of mass $p$. Symmetrize when evaluating pair conditions. Let $I$ be
the original mass within $A$ plus that within $B$. Remove those
originals from designation and postpone them until the end. Give
this change a budget of $I/2$. Each other original has cost
$h+D_g$ for demotion and postponement, except on $A\times B$ where
it remains designated and costs only $D_g$ to sacrifice its suffix
successes. Each old suffix event outside $P$ has cost $\ell(b_e)$
for postponement.

Form the following **bipartite** incidence problem with those costs
as capacities. Use one node for each relevant pair, with the same
node throughout all incidences. The two disjoint components are

* pairs in $K\times A$ versus pairs in $K\times B$,
* crossing originals in $A\times B$ versus old suffix events internal
  to $A$ or internal to $B$.

Within each component only, ignoring the internal originals already
postponed, a conflict joins the other legs of a triangle with a leg
in $P$ whenever one of them is a retained candidate original $g$
and the other has $b_e<D_g$. Either orientation suffices. In
particular **two exterior originals** conflict as well. Use the
actual triple incidence measure, restricted to these tests.
Let $M$ be minimum weighted measurable cover cost. Equivalently
it is the supremum matching mass of densities with the two stated
marginal capacities by [Round VI §4](../round-6/DEATH_RANK_DUAL.md).
Zero cost vertices can first be taken into the cover for free.
The other incidence marginals are absolutely continuous relative
to the capacities. The compact fractional cover and shared threshold
argument there also gives an attaining integral cover.

**Theorem.** For the fixed-prefix envelope,
$$
 \boxed{\displaystyle C-V_W\ge p^2/2-I/2-M .}                  \tag{1}
$$
For a trial history replace $V_W$ on the left by its actual score.
If all changed prefixes obtained with the proposed cover have upper
$U$, one may replace $C$ by $U$.

**Proof.** Carry out the indicated actions for every covered pair.
Promote all of $P$ and keep all other unpostponed events in their
old order. The new original graph is triangle-free. A triangle
with a vertex outside the two sides and one promoted pair would
have two surviving original arms and violate the cover. Inside the
two sides no internal original remains. A triangle with two new
originals would need just such an internal original.

Every unsacrificed retained original keeps its previous successes
against unpostponed events outside $P$. An earlier triangle needs
a newly promoted leg and the other arm strictly before the old
death. Inside the two sides this other arm has to be internal.
At a vertex of $K$ the first component applies. All such incidences
are covered. The triple argument is simultaneous and does not
change any event later in response to a different witness.

If total demoted mass is $r$, the lost old prefix costs
$hr-r^2/2\le hr$. Suffix successes on the demoted and sacrificed
originals cost at most their integrated $D_g$. Postponements of old
events cost at most the integrated $\ell(b_e)$. These bounds allow
overcounting loss, never gain. The prefix increment from promotions
is $(h-r)p+p^2/2$. Old successes at these events on retained
originals cost at most $(h-r)p$. Use $h+D_g\le1/2$ for the initially
removed mass. This proves (1) by counting only guaranteed successes.
Finite sampling of this one order preserves the almost-everywhere
tests. All credited comparisons use four distinct labels in the
limit. The cover is a choice on pairs, even when several third
labels force the same payment.

## 2. A test using only the original block

Suppose no empty subrectangle of $A\times B$ has side masses
**both** greater than $\alpha,\beta$ respectively. Empty means
zero original integral. Write $a=|A|,b_0=|B|,c=|K|$ and
$P=(A\times B)\setminus W$. Then
$$
 \boxed{\displaystyle
 C-V_W\ \ge\
 p^2/2-I/2-c(\alpha+\beta)/2
 -a(S\beta+h\alpha)-b_0(S\alpha+h\beta).}                     \tag{2}
$$
In particular at symmetric thresholds $\alpha=\beta=\tau$ the
subtraction after $I/2$ is $(1+c)\tau/2$.

To build the cover fix the shared vertex $x$. At any time $t$
let $A^+(t)$ be its live original neighbors in $A$ with $D>t$
and $B^-(t)$ its neighbors in $B$ already installed by $t$.
The product $A^+(t)\times B^-(t)$ is empty by the old witness
constraint. This holds at once for all $t$ for almost every $x$,
by $D_{ij}\le\max(b_{ik},b_{jk})$ on a common full-measure triple set.

For $x\in K$, if both original neighbor populations are at most
their thresholds, demote both populations. Otherwise suppose
the first is greater than $\alpha$. The other is at most $\beta$.
Let $u$ be the infimum time with $|A^+(u)|\le\alpha$.
It is positive and the displayed inequality holds at $u$ by
right continuity. Take all $A^+(u)$ and all $B$ contacts **strictly**
before $u$ into the cover. The latter have mass at most $\beta$
by the bound at each earlier time and continuity from below.
They include every original into $B$, so conflicts in the opposite
direction are covered as well. For a remaining original into $A$
its deadline is at most $u$, excluding any uncovered conflict.
Reverse the roles if the second population was above threshold.
The cost per such vertex is at most $(\alpha+\beta)/2$.

For $x\in A$ the only threats still relevant concern its live
originals into $B$ and earlier internal events into $A$. The same
rule sacrifices at most $\beta$ of those originals, and postpones
at most $\alpha$ of the events. If the cutoff is zero just sacrifice
the original population. These prices are at most $S$ and $h$
respectively. Interchange sides for $x\in B$. All cutoffs are
measurable using rational times. Take unions of the choices,
paying each node only once. Summing the upper costs proves (2).
If a block reaches the threshold for an empty rectangle the proof
still applies. No regularity of the profile at a conditional time
atom was assumed.

For example a spectral or cut discrepancy certificate can supply
the thresholds. With $W$ of mean $\theta>0$ on the block, an
empty subrectangle of masses $a',b'$ forces
$\|1_A(W-\theta)1_B\|_{\rm op}\ge\theta\sqrt{a'b'}$ by its
normalized indicators. The operator uses whole-space measure. A
rectangle norm bound gives the analogous $\theta a'b'$.
All these statements are about the actual binary designation.

### A connected nonbipartite family with rectangular holes

Use left and right parts of sizes .440 and .559. Inside them take
respectively $A,B$ of mass $1/8$ each, and disjoint from these
take $U,V$ of mass .010 each, one per side. Start with all crossings,
remove $U\times V$, and join the remaining .001 vertex population
only to $U,V$. It is independent. Modify $A\times B$ as follows.
Divide each block into $N=2^{26}-1$ equal atoms labelled by the
nonzero binary vectors of length 26. A crossing is missing exactly
when the binary dot product is one. The graph is triangle-free,
connected in the support sense, and contains a positive pentagon
through the .001 part, $U$, a regular right vertex, a regular left
vertex and $V$. All missing crossings are unions of rectangles.

For an empty subrectangle take all labels met in positive mass.
If the first label set spans dimension $d$, it has size at most
$2^d$, and the second is contained in an affine solution space
of size at most $2^{26-d}$. Consequently the product of the two
masses is at most $2^{26}/(64N^2)$. Use
$\tau=2^{13}/(8N)$, $p=2^{25}/(64N)$, $I=0$, $c=3/4$.
Equation (2) gives
$$
                      C-V_W> .000017 .
$$
The [rational checks](block7.py) also give a continuous region
containing these data by weakening the input thresholds. In
particular absence of **any** positive missing rectangle is
unnecessary. The argument neither counts these atom pairs in the
limit nor assumes that the optimizer treats clones identically.

## 3. A structural consequence of the global Hessian

At global attainment both the original relation and its complement
are, modulo null sets, **countable unions of monochromatic
rectangles**. More precisely one can choose a common countable
basis so that almost every pair lies inside such a rectangle of its
own color. The signed time
$$
            H(x,y)=1_W D_{xy}-1_E d(b_{xy})
$$
has a representative continuous at almost every pair in a separable
metric representation. This conclusion is about the optimum. It
does not follow for all binary graphons from approximation by steps.

Indeed by [the pair formula](../round-5/PAIR_BOUND.md) and the
[vertex Hessian](../round-6/VARIATION.md),
$$
 12C-h-f_x f_y-R_{xy}-R_{yx}-H(x,y)=M(x,y)
$$
is a bounded positive semidefinite integral kernel. Here $R_{xy}$
is the strict comparison of the incident original death measure
$\mu_x$ with the incident suffix birth measure $\nu_y$ on the old
time axis. We justify the required separable Gram representation.
To see why the positive compact operator of $M$ has summable
eigenvalues, observe that the trace on every finite cell-constant subspace is at most
$\|M\|_\infty$ by normalized indicators. Take refining generating
partitions and apply monotone convergence to the eigenfunction
expansion of these traces. Hence the vector of eigenfunctions
weighted by square roots of their eigenvalues lies in $\ell^2$ at
almost every vertex. Its pairwise inner product equals $M$ almost
everywhere by the Hilbert-Schmidt expansion and convergence of
the pointwise series.

Map a vertex to this vector, its degree and the two finite incident
measures in the weak topology. These are separable metric factors.
The two strict comparison integrals are continuous at every pair
of images with zero product mass of ties, by weak convergence
and the continuity-set theorem. Almost every independent pair
has this property since the unconditional clocks are atomless.
The formula for $H$ therefore proves the assertion. By the
[clock rigidity](RANK7.md) and absence of an initial plateau at
global attainment, $H$ has strict sign almost everywhere. Take
basic open product neighborhoods of that sign and pull them back.
Discard all null rectangles in this countable system. This proves
both color statements and, by the same argument, the statement for
any open range of signed times at continuity points.

In particular an original region of positive mass having no cover
by positive original rectangles precludes attainment. If the
presentation used a pullback, project each product back by taking
the two supports of the conditional membership probabilities.
Independence of the two coordinates preserves monochromaticity
modulo null sets. This transfers the assertion to the original
binary designation. The countable cover need not be a finite
partition into twins.

For a concrete obstruction on the **original** color, put an
open dense set $O$ of measure in $(0,1)$ on the circle, for example
the union of open arcs of lengths $2^{-j-4}$ about an enumeration of
the rationals starting at $j=1$. On a positive crossing block of
a properly split graph let the missing pairs be $x+y\in O$ in
normalized circle coordinates, with every other crossing present.
The holes are a union of rectangles. No positive rectangle of
originals exists in this block. The convolution of two positive
indicator functions on the circle is continuous by translation
continuity in $L^2$, nonnegative and positive on an interval, so
its integral on $O$ is positive. Section 3 excludes the entire
family from global attainment. Interchanging the roles of the two
colors gives an obstruction on the other color as well. No uniform
gap over all choices of $O$ is asserted.

The closed input box for the quantitative example in §2 is
$p\ge1/128$, $c\le.751$, $\tau\le.0000153$, $I\le10^{-7}$.
The same strict global gap follows by adverse endpoints.
