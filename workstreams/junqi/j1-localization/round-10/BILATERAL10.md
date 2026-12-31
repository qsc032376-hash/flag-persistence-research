# H49 · One deletion across both sides of a cut

Use unordered edge mass and whole-space vertex mass. $C$ denotes
the unrestricted asymptotic designated supremum, $V_W$ the optimized
envelope of a triangle-free designated prefix. Write $f$ for its
degree and $h=\int f/2$. Use the [benchmark](../../e6-final/BENCHMARK.md)
$B_-=.04372729422144104836<B_*\le C$.

## A two-sided test for Focus 2

Suppose $h\ge.24007$, $f\le.532$ almost everywhere. Take **any**
test cut of masses $a,b\in[.4995,.5005]$. Both sides may have
internal originals. Let $w_A,w_B$ be the relative cross-omission
degrees on the two sides, each divided by its opposite mass.
For example $w_B(j)=1-\int_A W(i,j)\,di/a$. If
$$
 |\{i\in A:w_A(i)>.184\}|+|\{j\in B:w_B(j)>.184\}|\le.0375,
                                                               \tag{1}
$$
then
$$
                     C-V_W>5\cdot10^{-9}.                    \tag{2}
$$
These are **CLOSED-GLOBAL** tests. They impose no lower degree
on removed vertices. For the [four Focus signatures](../round-9/J1_FRONTIER_ROUND9.md)
the degree hypotheses follow from the chart, including
$17/32<.532$. Hence a global candidate must violate (1) on
**every** cut in this aspect interval, even if the cut is
unrelated to the maximum-degree pivot.

Here is the stronger adaptive form. Delete the columns $Y$ with
$w_B>.184$. On $B\setminus Y$ recompute relative row omissions,
then delete just the rows $X$ with recomputed fraction above $.20$.
It suffices that $e=|X|+|Y|\le .0375$. This includes (1),
since for $|Y|\le.0375$ every such row initially missed a fraction
greater than $.20(1-.0375/.4995)>.184$. In the retained cut,
rows miss at most $.20$, columns at most
$.184\cdot.4995/(.4995-.0375)<.20$, and the smaller normalized
part has mass at least $(.4995-.0375)/(1-.0375)=.48$.
The theorem below applies. Either orientation may be used.
Ties at both cutoffs are retained.

For any column selection followed by a row selection, if $D$ is
the initial mass of crossing holes, the retained mass equals
$$
 D-a\int_Y w_B -(b-|Y|)\int_X w_{A\mid B\setminus Y}.
$$
The intersection $X\times Y$ is counted in the first integral only.
One may vary the column threshold or split a degree atom on a
private pullback. For example, with $|X|\le x$ a sufficient initial
column cap off $Y$ is $.20(1-x/a)$. In all such extensions verify
the retained conditions and use one successful cut and deletion.

## General retained cut theorem

Under the same $h,f$ bounds delete any measurable exterior set
of mass $e$. Suppose the retained set, normalized by $c=1-e$,
admits a cut with both relative caps at most $.20$. Its smaller
aspect $\alpha$ and $e$ may be anywhere in **one** of the
following rows. Each implies (2). The column $U$ bounds the
retained designated score after normalization.

| $\alpha$ | maximum $e$ | $U$ |
|---|---:|---:|
| [.475,.478] | .031 | .043447241271320 |
| [.478,.480] | .035 | .043381418710184 |
| [.480,.4825] | .0375 | .043340846991103 |
| [.4825,.485] | .0404 | .043284494584661 |
| [.485,.490] | .0425 | .043237145977669 |
| [.490,.495] | .0475 | .043123585382397 |
| [.495,.500] | .050 | .043056101328729 |

The intervals are closed. At shared endpoints the larger
permitted deletion can be used. This allows deletion entirely
on one side if the corresponding aspect holds. Compared with
[Round IX](../round-9/JOINT9.md), this allows larger exceptional
mass and column cap under a **joint** retained condition.
Round IX remains applicable without a row cap when the
hypotheses there are satisfied.

**Proof.** Retained vertices on either side have common opposite
neighbors of positive measure in pairs, by the $.20$ cap. Hence
the retained original graph is proper almost everywhere by
triangle-freeness. Let $P$ denote all original mass incident
to the deleted set $E$ and $I_E$ its internal original mass.
By Mantel
$$
 P=\int_E f-I_E\le .532e,\qquad
 P\ge P_0=(.24007-c^2/4)_+ .
$$
Thus the retained mean cross omission satisfies
$$
 0\le\kappa=1-\frac{h-P}{c^2\alpha(1-\alpha)}
 \le1-4(.24007-.532e)/c^2<.055 .
$$
The last expression increases up to $e=.05$, since
$2\cdot.24007<.532$.

Apply the [absolute fill clock](../round-9/TAIL9.md) with
$n=480$, 120 fill intervals, caps $96/480$ on both sides and
$[0,550/10^4]$ for $\kappa$. Use the full negative fill rate
after padding. For each aspect interval $[a_0,A_0]$ compute
$$
 U=\left\lceil F_{\rm up}(a_0)+
 \max(a_0(1-a_0)\Psi,A_0(1-A_0)\Psi)\right\rceil_{10^{-15}} .
$$
Here $\Psi$ is the terminal signed potential from R9 (3).
The new strip numerator is at most
$480\cdot10^7\cdot550\cdot480^2\cdot120^2<10^{23}$ in
128-bit arithmetic. All other integer bounds are those of
[R7](../round-7/FOCUS7_CLOCK.md#integer-bounds). Grid slopes
use every incident cell, so the trilinear comparison applies
on all faces and along simultaneous clock increments. The
padded initial segment has zero debit. This is a continuous
path bound for the same retained labels and their actual nested
pair sets. There is no sampling of representative parameter points.

Apply [R5 reweighting](../round-5/UNIFORM_DELETION.md) once
to the whole removed set with multiplier $v=1.001$. For any
score $q$ at the original input,
$$
 C-q\ge g(e)=
 \frac{[v-(1+(v-1)e)^4]B_--(v-1)c^4 U}{v}
 +(v-1)P_0^2/2 .
$$
First raise any conservative original death tags below the
prefix endpoint to that endpoint, which can only increase the
score and is feasible by triangle-freeness. The contribution with zero removed labels is at most
$c^4U$ by ignoring exterior witnesses. Contributions with at
least two include the prefix comparisons between originals
incident to $E$ of mass $P^2/2$, and the coefficient on
$C$ is positive throughout. These terms are disjoint, regardless
of which side the removed labels belonged to. The argument uses
the marked sampling theorem and applies to limits with the stated
hypotheses. It allows splitting atoms on a common pullback.

The first fraction has derivative at most
$-4(v-1)B_- (1-c^3)/v$ since $U<B_-$. The other derivative
is at most $(v-1)e/4$ since $P_0\le e/2$ and $P_0'\le1/2$
where differentiable. As $1-c^3\ge(3-3\cdot.05)e$, the sum
is nonpositive. The [exact checks](bilateral10.py) at the
seven right endpoints therefore cover all deletion masses.
The [smallest rational margin](certificates/bilateral10.log)
exceeds $5\cdot10^{-9}$, so (2) holds even after taking the
supremum. This gives no uniform upper below $B_*$ when the
comparison only controls $C-V_W$.

**Boundary.** No implication is claimed from $h,p$ alone.
If many rows and columns miss more than $.20$ of the other side,
deleting enough of them can exceed the aspect-dependent fee.
Cut existence and the survival of both caps are substantive tests.
The theorem uses neither a minimum-degree theorem on the deleted
vertices nor a sum of independent root budgets.
