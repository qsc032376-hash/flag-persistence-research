# H63. Selecting a retained split by common neighbors

This **CLOSED-GLOBAL** criterion takes the degree distribution
and medium-degree overlap inside a high-degree set. No pivot cut
or prescribed bipartition is required. It gives a second proof on
the [four families](FOCUS12.md).
The previous [H57 matched pair](../round-11/LAYERS11_EXAMPLES.md)
still prevents determining the retained-cut test from first and
second moments alone.

## Theorem

Use the asymptotic designated objective, with unordered pair
measure and whole-space vertex masses. Let $W$ be a triangle-free
graphon with degree $f\le .501$ a.e., $h=\int f/2\ge .24007$.
Partition its labels into
$$
 L=\{f<.288\},\qquad M=\{.288\le f<.485\},\qquad K=\{f\ge.485\}.
$$
Put $e=|L|$, $m=|M|$, $s=e+m$. Suppose
$$
 .014\le e\le .021,\qquad \int_L f\le .24e,\qquad s\le .080.
$$
Allow a set $R\subset M$ with $|R|\le .002$ and
$d=e+|R|\le .021$. Suppose for almost every pair $i,j$ in
$M\setminus R$ that
$$
                 \int_K W(i,z)W(j,z)\,dz>0.                  \tag{1}
$$
An empty medium class is permitted. Then
$$
                     \boxed{C-V_W>1.02\cdot10^{-5}}.              \tag{2}
$$
Here $C$ is the unrestricted supremum and $V_W$ the fixed-prefix
supremum. No upper below the biclique benchmark is asserted from (2).

### Extracting a proper split

Normalize $K$ temporarily to probability one. Its relative minimum
degree is at least $\gamma=(.485-s)/(1-s)\ge .405/.920>2/5$.
Here is a direct measurable split. For a typical anchor $u$ write
$N(u)=\{z\in K: W(u,z)>0\}$, of relative mass $w\ge \gamma$.
By triangle-freeness and Fubini, almost every adjacent pair has
disjoint support neighborhoods up to null sets. Divide labels $i$
of $K$ according to whether $N(i)$ meets $N(u)$ in positive mass.

* For almost every $i$ with positive overlap, a typical common
  neighbor has neighborhood disjoint from $N(i)\cup N(u)$ and
  of mass at least $\gamma$. Thus $|N(i)\cap N(u)|\ge
  w+2\gamma-1>w/2$, the strict step using $5\gamma>2$.
  Any two such typical labels have positive common neighborhood.
* If the overlap vanishes, the neighborhood lies off $N(u)$ up
  to a null set. Two such typical labels have positive common
  neighborhood because $2\gamma>1-w$.

Both classes are therefore independent a.e. The overlap test
is measurable by integration. Return to whole-space masses.

Call the two parts of $K$ by $K_1,K_2$. Each medium label has at
least $.288-s$ degree into $K$. If it meets both parts in positive
measure, triangle-freeness at incident positive edges in each part
gives degree into $K_i$ at most $|K_i|-(.485-s)$. This would
bound its degree into $K$ by $.030+s<.288-s$. Thus a.e. medium
label meets exactly one part. These assignments are measurable by
integration. By (1) all retained medium labels meet the same part
up to null sets, and their induced original graph is empty by
triangle-freeness. In each argument use Fubini and the zero
triangle integral to apply neighborhood disjointness almost
everywhere. We can place all retained medium labels on the
opposite part. This gives a proper retained cut with one part
entirely in $K$ after deleting $L\cup R$.

### A scalar sufficient condition for choosing the tags

The test (1) can also be checked without exhibiting $R$ under
the following additional width bound. Write $k=1-s$,
$H_0=h-\int_{L\cup M} f$ and require
$$
             k/2+\sqrt{k^2/4-H_0}<2(.288-s).                  \tag{3}
$$
The product of the two masses of the proper split on $K$ is at
least $H_0$, so neither exceeds the left side. Two medium labels
assigned to the same part now share positive $K$-neighbor mass
by the sum of their degrees. Medium labels meeting opposite
parts have zero such overlap. Consequently the **ordered** mass
$Z$ of pairs in $M^2$ with zero integral in (1) is exactly
$2t(m-t)$ where $t$ is the smaller assignment mass. Put
$\eta=\min(m/2,.002,.021-e)$. The test $Z\le 2\eta(m-\eta)$
implies $t\le\eta$ by monotonicity. Delete the smaller assignment.
This corollary requires (3). The main theorem uses (1) directly
even if (3) fails, as in the most asymmetric examples. No sum
of witness counts is used as a credit.

### Caps, aspect and retained density

Set $c=1-d$. The retained original mass $H$ in whole units satisfies
$$
 H\ge h-\int_{L\cup R} f
 \ge .24007-.24d-.245\min(d-.014,.002)
 >\max(.501\cdot.478 c,\ .973c^2/4).
$$
The first inequality discards the nonnegative internal mass of
the deletion. For the strict bounds check $d=.014,.016,.021$
since the two differences are concave on each piece.
The normalized smaller aspect $\alpha$ satisfies
$H\le .501 c\alpha$, whence $\alpha\ge.478$.
Also $H\le c^2\alpha(1-\alpha)$, so the relative mean omission
$\kappa=1-H/[c^2\alpha(1-\alpha)]$ lies in $[0,.027]$.

On a closed aspect interval $[a,A]$ let $(d_1,d_2)$ be
$(.485,.288)$ if the smaller part consists of high labels,
and $(.288,.485)$ otherwise. At equal masses choose either
valid orientation. The caps in increasing order of part size are
$$
 k_1=1-\frac{d_1-.021}{.979(1-a)},\qquad
 k_2=1-\frac{d_2-.021}{.979 A}.                               \tag{4}
$$
Indeed a retained vertex of full degree at least $d_i$ keeps
degree at least $d_i-d$ and $(d_i-d)/(1-d)$ decreases with $d$.
These estimates also work if the chosen split has fractional
membership on an atomless extension.

### Retained score certificate

Apply the [H57 asymmetric retained clock](../round-11/LAYERS11.md)
with (4) in place of its two caps, using only the general
proper-cut argument of [H53](../round-10/FOCUS10_CLOCK.md)
and the [absolute fill clock](../round-9/TAIL9.md).
In particular the following table **does not invoke** H57's
deletion theorem at different parameters. All retained quantities
in this step are normalized on the complement of $L\cup R$.

| Aspect | high part | cap numerators over 280 | upper |
|---|---|---|---:|
| [.478,.486] | smaller | 26,123 | .043489371930236 |
| [.478,.486] | larger | 134,8 | .043501696418471 |
| [.486,.493] | smaller | 22,126 | .043461049656568 |
| [.486,.493] | larger | 132,11 | .043420090752075 |
| [.493,.500] | smaller | 19,128 | .043516208991461 |
| [.493,.500] | larger | 130,15 | .043400985483992 |

For reproduction set $n=280$ and $K_i=\lceil n\max(k_i,.027)\rceil$.
The [integer reader](focus12_retention.py) takes inputs
$$
 (n,n/4,K_1,K_2,10^4a,10^4A,0,270,K_1,K_2,n,n,270).
$$
There are no internal originals, layer discounts or transport
reservations. Use relative remaining omissions $M_r$ and the
clock $1-M_r/.027$ with the initial interval up to
$1-\kappa/.027$ prepended at zero installed internal mass and
zero protected dead mass. The two radii use actual installed
internal masses. For $z=\alpha(1-\alpha)$ the fill rate inside
the outer factor $z$ is $-.027z$ times the relative dead mass.
Apply the [signed incident-cell interpolation](../round-7/FOCUS7_CLOCK.md)
to the same protected chronology, taking the maximum upper slope
over every incident cell. This controls both moving coordinates
at simultaneous steps and tangential motion at a threshold,
without permuting the installed labels. The full negative fill
rate is retained in the recurrence. The initial padding also covers
$\kappa=0$. From the terminal rational $\Psi$ take the upward
$10^{-15}$ ceiling of
$$
              F_{\rm up}(a)+\max(a(1-a)\Psi,\Psi/4),
$$
dropping the nonpositive quadratic omission term and using the
decreasing profile on this aspect range. All cap and aspect
endpoints are included. The [receipt](certificates/focus12_retention.log)
gives the exact rational for each row. The R7 integer bounds
apply at $n\le280$, and the extra H53 strip numerator is below
$280\cdot10^7\cdot270\cdot280^2\cdot70^2<10^{22}$ in 128 bits.
Forward and backward propagations use signed-overflow traps and
agree. Each row also has a slower Python comparison on both
$n=48$ and $80$. Thus every normalized retained designated score
is bounded by $U=.043517$.

### Reweight once

Normalize protected death marks through the end of the prefix
as in [H49](../round-10/BILATERAL10.md) and call the resulting
full score $q$. Multiplication of the deleted labels' mass by
$v=1.30$ gives at least $vq-(v-1)c^4U$ before renormalization.
Indeed all comparisons touching the union receive multiplier at
least $v$. The others have total mass at most $c^4U$ after
ignoring exterior witnesses. The marked sampling argument of
[R5](../round-5/UNIFORM_DELETION.md) applies to the same labels
and order. Thus
$$
 C-q\ge
 \frac{[v-(1+(v-1)d)^4]B_--(v-1)c^4U}{v},\qquad
 B_-=.04372729422144104836.
$$
The coefficient of $C$ before substitution is positive because
$v>(1+.021(v-1))^4$, and $B_-<C$ by the
[benchmark](../../e6-final/BENCHMARK.md). The right side is
decreasing since $U<B_-$. Its value at $.021$ is
$$
 \frac{3317277340803553200913161725151}
      {325000000000000000000000000000000000}>1.02\cdot10^{-5}.
$$
This bound survives the supremum over histories. No global
attainment hypothesis on the input order is needed for (2).
The comparison is with $C$. Arbitrary Betti extensions and an
all-order ceiling below $B_*$ are outside this conclusion.
