# Structural classification of the 76 global chart rows

Use the archive's global maximum-degree neighborhood chart and its exact
density floor $h\ge .19459467983998$. All bins are closed, including their
endpoints in limits of finite graphs. Number the [input rows](../global.chart.txt)
from one, excluding the header.

| Structural conclusion under this floor | Rows |
|---|---|
| Impossible | 6, 9, 12, 20, 45, 46, 47, 51, 68 |
| Attained in a limit, with a unique graph up to relabeling and null sets | 71, 74 |
| Attained by an explicit finite graph | All other 65 |

Every witness satisfies $\sigma>10^{-3704}$ and the strict inequality
$h>.19459467983998$. These are statements about parameter projections.
No persistence score is asserted for a graph from the table. In
particular the existence of witnesses shows why discarding more of these
entire closed rows will require further hypotheses or a score argument.

The [machine-readable bounds](bounds.json) are in chart order. Each
record has the seven indices, status and a rational upper bound on $h$.
`IMPOSSIBLE` is conditional on the stated floor, with zero a sentinel.
`OPEN` retains the row for score analysis. In 47 retained rows the bound
strictly improves the top of the $h$ bin. The [three focused rows](../focused.chart.txt)
are copied as open with their given upper density. This proof concerns
the global chart only.

## 1. Maximum-degree identities

Choose a maximum-degree vertex in a nonempty triangle-free graph. Let
$A$ be its independent neighborhood of mass $p$ and let $B$ have mass
$b=1-p$. Write $z=pb$, $\beta=\max(p,b)$. Use vertex units $1/n$ and
unordered edge units $1/n^2$. Write $c=z-D$ for crossing edge mass,
$i$ for edge mass in $B$ and $h=c+i$. On $B$ let $t$ be degree into $A$,
$g$ internal degree, $m=p-t$ and $u=p-t-g$. Thus $u=m-g\ge0$,
$\int_B m=D$, $\int_B g=2i$ and $\int_B u=D-2i$.
Write $f$ for original degree and $Q_g=\int_B g^2$.
The unordered one-edge triple mass satisfies
$\sigma=h-\int f^2$ by summing $1-f(v)-f(w)$ on original edges.

Basic constraints are $2h\le p$, $c\le p^2$, $2i\le D$ and
$4i\le b^2$. Put
$$
 G=\min\left(p,\frac{b+\sqrt{b^2-4i}}2\right).
$$
Both $g$ on $B$ and $f$ on $A$ are at most $G$. Indeed their neighborhoods
are independent sets of $B$. For any such set of mass $j>b/2$, every
edge in its complement forces at least $j$ missing incidences into the
set. If the missing cross area in this split is $L$, summing those
incidences with internal-degree multiplicity gives at most $(b-j)L$.
The complement therefore has edge mass at most $L$, so
$i\le j(b-j)$. Smaller $j$ already satisfy the asserted bound.

For every internal edge $vw$ the two $A$ neighborhoods are disjoint and
so are the two $B$ neighborhoods. Consequently
$$
 T:=\int_B tg\le pi,\qquad Q_g\le bi,\qquad
 pi\le\int_B mg=Q_g+\int_B gu .
$$
In particular
$$
                  (2p-1)i\le G(D-2i).                             \tag{1}
$$
Replacing $G$ by $b$ also gives $i\le bD$, hence $h\le z-pD$.
The two degree caps imply
$$
           \sigma\ge h-Gc-p(h+i)=(1-2p)h+(p-G)c .                \tag{2}
$$
For any crossing edge $av$, $a\in A$, its two neighborhoods in $B$
are disjoint, so $f(a)+g(v)\le b$. Integrating,
$\int_A f^2\le bc-T$. Also
$\int_B f^2=p(h+i)-\int_B f u$. Substituting
$T=2pi-Q_g-\int_B gu$ gives the more useful bound
$$
        \boxed{\sigma\ge i-Q_g+\int_B t u\ge pi.}                \tag{3}
$$

### Mixed present and missing pairs

For the graph consisting of the crossing edges only, the one-edge triple
mass is $\sigma_c=S_A+S_B$ where
$$
 S_A=\int_A f(b-f),\qquad S_B=\int_B t(p-t).
$$
Count a present $av$ and a missing $a'w$. If $aw$ is missing, use the
triple $a,v,w$ with at most $p$ mass of choices for $a'$. If present,
use $a,a',w$ with at most $b$ mass of choices for $v$. Repetition of
the free vertex is allowed. Thus $cD\le pS_A+bS_B$.
Now $\sigma_c-\sigma=2T+Q_g-i\le pi$. For $p\le b$ this immediately
gives $cD\le b\sigma+pb i$. For $p\ge b$ use $S_B\ge T$ since $m\ge g$.
Then
$$
 cD\le p\sigma_c-(p-b)T
     =p\sigma+T+p(Q_g-i)\le p\sigma+pb i.
$$
Thus for either orientation
$$
 \boxed{cD\le\beta\sigma+zi.}                                   \tag{4}
$$
This strengthens the old mixed comparison when $p>b$. Substituting
$i=h+D-z$ gives $z(z-h)\le D^2+\beta\sigma$. Combining (3) and (4)
also gives $D(z-D)\le(\beta+b)\sigma$.

Finally Jensen on $A,B$ gives
$$
 z(h-\sigma-4h^2)\ge ((1-2p)h-i)^2=(z-2ph-D)^2.                 \tag{5}
$$
All inequalities survive passage to subsequential limits. No attainment
assumption about the maximum degree in a graphon is needed.

## 2. Exact closed-interval certificate

For row $(x,y,k,s,d,0,0)$, read the two orientation intervals for $p$
as $[j,j+1]/16$ for $j=x,y$. Use $[k,k+1]/32$ for $h$,
$[s,s+1]/128$ for $\sigma$ and $[d,d+1]/32$ for $D$. First enforce
the exact density floor and $\sigma\ge 10^{-3704}$. A bound at the bin top or at
$\max z-d/64$ follows from $2i\le D$ directly. For every other proposed
upper the checker raises the lower endpoint of $h$ to that rational bound
and tests for a contradiction. For a proposed exclusion it keeps the
original lower endpoint after the floor. It uses exactly 512 equal closed
subintervals of each orientation and three fixed passes of the following
inequalities. No subdivision choices or bound generation occur in replay.

Write $p\in[a,A]$, $b\in[b_-,b_+]$, $z\in[Z_-,Z_+]$ from the endpoints
and the possible maximum at $1/2$. Write $h\in[L,H]$,
$D\in[d_-,d_+]$, $\sigma\in[s_-,s_+]$. Reject empty intervals, including
$2L>A$. Initialize using
$$
\begin{aligned}
 d_-&\ge Z_- - A^2,\\
 d_+&\le\min\{Z_+,2(Z_+-L),(Z_+-L)/a,Z_+-L+s_+/a\},\\
 H&\le\min\{Z_+,A/2\}.
\end{aligned}
$$
These follow from $c\le p^2$, $h\le z-D/2$, $h\le z-pD$ and (3).
If $2d_+\le Z_-$, the function $D(Z_--D)$ is increasing on the range.
The smaller quadratic root using $(\max(A,b_+)+b_+)s_+$ as upper bounds
$d_+$ when its discriminant is positive.

Each pass applies
$$
\begin{aligned}
 H&\le\min\{Z_+-d_-/2,\ Z_+-a d_-,\ Z_+-d_-+b_+^2/4\},\\
 d_-&\ge\max\{Z_--H,\ \sqrt{[Z_-(Z_--H)-\max(A,b_+)s_+]_+}\}.
\end{aligned}
$$
The square root uses (4). Take $i_-=[L+d_--Z_+]_+$ and test
$4i_-\le b_+^2$. Use $G_+$ evaluated with $A,b_+,i_-$.
For $a>b_-$, (1) requires
$(a-b_-)i_-\le G_+[2(Z_+-L)-d_-]$ and gives
$H\le Z_+-d_-+G_+d_-/(2G_++a-b_-)$. For $a\le b_-$ the first test
is automatic because the right side is nonnegative on a feasible cell.
Intersect these bounds with the previous ones.

For (5) the left side is at most $Z_+(L-s_--4L^2)$ on any feasible
cell because $L>1/8$ and variance is nonnegative. A lower bound on the
absolute value before squaring is
$$
 \max\{0,Z_--2AH-d_+,d_-+2aL-Z_+,(2a-1)L\}.
$$
For (2) use the lower bound
$\min\{(1-2A)L,(1-2A)H\}+(A-G_+)[Z_--d_+]_+$
from $h-A(h+i)-G_+c$. The checker uses scale $10^9$ on $p$ and
$10^{18}$ on $h,D,\sigma$. The lower on $\sigma$ retains the exact rational $10^{18}/10^{3704}$ in these units for bin zero. Every integer division and square-root
rounding is outward. Rejections are strict. Each recorded bound retains
all assignments not contradicted by its proof.

## 3. Exact witnesses and the regular endpoint

The [witness table](witnesses.txt) has 64 entries in units $1/10000$.
Split $A$ into masses $a_1,a_2,p-a_1-a_2$ and $B$ into $Z,U,V,T'$
of masses $z_0,u_0,v_0,t_0$ in table columns `z,u,v,t`. Include all
edges from $Z$ to $A$, from $U$ to the first part of $A$, from $V$ to
the second, and between $U,V$. Connect $T'$ to $A$ with relative
biregular density $\rho$ from column `rho`. No other pairs are original.
For a finite realization split $T'$ and $A$ each into 10000 equal
classes and join each $T'$ class to the next $10000\rho$ classes cyclically.
The $A$ subclasses may be refined along its three parts. Taking a large
common denominator realizes all counts. The graph is triangle-free since
$U,V$ have disjoint neighbors on $A$. Each vertex of the nonempty $Z$
has degree $p$ and neighborhood $A$. The checker recomputes the other
degrees, maximum, density, one-edge triples and chart memberships.

In row 44 the orientation $p\ge9/16$ fails (5), as also checked by the
fixed slices. The other gives $7/16\ge p\ge2h\ge7/16$, so $h=7/32$
and the degree variance vanishes. A finite example is $K_{8,8}$ minus
a perfect matching. The remaining two witnesses are limiting and have
additional structure.

## 4. Rows 71 and 74 force one four-class limit

Both have $h\ge7/32$ and $D\ge1/16$. Thus
$$
  7/32\le h\le p(1-p)-D/2\le1/4-1/32=7/32.
$$
All inequalities are equalities, forcing $p=b=1/2$, $D=1/16$,
$i=1/32$, $c=3/16$. In particular $m=g$ almost everywhere on $B$
because $\int_B(m-g)=D-2i=0$. By (1) and its derivation,
$pi\le Q_g\le bi$, so $Q_g=bi$ and $g(v)+g(w)=b$ on almost every
internal edge. The following direct stability argument handles sequences
approaching a boundary, including nonconstant choices of the root.

Take any finite sequence converging in these parameters. On $B$ we have
$\int_B(p-f)=o(1)$ and $\int_B g(p-f)=o(1)$.
The latter integral counts the sum of endpoint deficits over internal
edges in normalized units. As $i\to1/32$, some internal edge has both
endpoint degrees $1/2+o(1)$. Their two full neighborhoods are independent
and disjoint. Use them as parts $X,Y$ and assign the remaining $o(n)$
vertices arbitrarily. Each part has mass $1/2+o(1)$ and together they
span only $o(n^2)$ internal edges. Summing the opposite-part size minus
the crossing degree on $B$ gives $o(n^2)$ missing cross pairs incident
to $B$, using $\int_B(p-f)=o(1)$ and the internal-edge bound. All cross
pairs joining $A\cap X$ and $A\cap Y$ are absent by independence.

Thus the graph differs in $o(n^2)$ pairs from a complete balanced
bipartite graph with one rectangle deleted, allowing $o(n)$ vertex
adjustments to balance the parts. Write $r,s$ for subsequential limiting
masses of $B\cap X,B\cap Y$. They satisfy
$$
 r+s=1/2,\qquad rs=i=1/32,\qquad
 \{r,s\}=\{(2-\sqrt2)/8,(2+\sqrt2)/8\}.
$$
The deleted rectangle has side masses $s,r$. Up to reflection, the four
classes in path order have masses $r,r,s,s$, since $A\cap Y$ joins
$B\cap X$ and $A\cap X$ joins $B\cap Y$. This proves the limit
identification up to relabeling and null sets. The degree second moment
is $1/8+r^3+s^3$, giving $\sigma=1/64$, the shared endpoint of both bins.

For realization take rational $r_j+s_j=1/2$ tending to $r,s$ and rational
$\epsilon_j\downarrow0$ smaller than both. In the witness construction
take $a_1=r_j$, $a_2=s_j$, $z_0=2\epsilon_j$,
$u_0=r_j-\epsilon_j$, $v_0=s_j-\epsilon_j$, $t_0=0$, $p=1/2$.
Vertices in $Z$ have maximum degree $1/2$, and the chart parameters tend
to the asserted common endpoint. This distinction between finite and
limiting membership matters because the two class masses are irrational.

## Replay

Run from this directory with Python 3.10 or newer.

~~~sh
python3 -BS verify.py | diff - replay.log
~~~

The [verifier](verify.py) uses only standard-library integer and rational
operations and the supplied data. It checks the two archived input hashes,
the fixed subdivisions, the proposed density bounds and all witness
parameters. It does not enumerate candidate graphs or optimize any path.
The stability argument is mathematical. No formal kernel verification
is claimed.
