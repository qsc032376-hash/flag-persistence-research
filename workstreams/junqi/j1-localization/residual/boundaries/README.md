# Boundary audit and a joint discount from the two rank clocks

**PROVED.** Use the triangle-free designated score, any chronological
completion, prescribed fractional edit $s=D_*$ and unordered masses of
[J1.3](../../ANNULI.md). Each line gives
$$
 \sigma\le s^2/N\quad\Longrightarrow\quad q\le B_*-c_0s^2 .
$$

| Density | $N$ | $c_0$ | Certified coefficient rounded down |
|---|---:|---:|---:|
| any | $11$ | .106 | .106014939 |
| any | $8$ | .052 | .052770916 |
| any | $29/4$ | .007 | .007877110 |
| $h\ge.1945$ | $13/2$ | .007 | .007194958 |

In finite order add $1/(8n^2)$ on the right. Either use $s$ itself
or replace $s$ in both places by any $\rho\in[0,s]$. In particular
the last line gives a gap at least $.007\rho^2$ for $s\ge\rho>0$
under $\sigma\le 2s^2/13$. This goes beyond the previous
[Junrui test with $5/44$](https://github.com/qsc032376-hash/flag-persistence-research/blob/7127342f9c3b235a076ce00216e5168080e939b3/workstreams/junrui/v2/f3259de3fbd3ba5fd009/README.md)
and uses the same measurement of edit. The proof does not depend on
that test or on the separate high-tail certificate.

## 1. Rank discount

In [the rank comparison](../../ranks/README.md), keep the orientation,
notations and costs of (1), (1a) with $\zeta=1.27$. Assume $a,b>0$
and $D>0$. Write $r=\sqrt{8D/(ab)}$ and $u=x/a,v=y/b$ on the same
completed monotone path as (4) there. The following extra deduction from
the right side of (1) is valid simultaneously with the stated universal choice in (1a).
$$
 \Lambda_\mu(r)\min(a^2,b^2)D,\qquad
 \Lambda_\mu(r)=
 \begin{cases}
  \mu-2r+(10/3-\mu)r^2,&0\le r\le1,\\
  4/3,&r>1.
 \end{cases}                                                   \tag{6}
$$
Use $\mu=13/6$ unconditionally. One may take $\mu=8/3$ if
each initial vertex misses at most $2/5$ of the opposite part.
At $D=0$ or with an empty part the deduction is zero.

**Trim factor.** Let $H$ be the decreasing function in rank equation
(5) and $H_0=8/3$. In the opposite error (3), write $d(z)$ for
the multiplier $2-z$ at the opposite radius $z$. We may ensure
$$
 H_0-d(z)H(z)/2\ge \mu z^2,\qquad H_0-H(z)\ge(5/3)z^2.          \tag{7}
$$
For the first inequality with $\mu=13/6$, the left side is
$(28-8z)z/9$ up to $3/4$ and $19/6-1/z$ thereafter. It is concave,
including at the join, and the chord gives $(13/6)z$. The second
inequality follows from convexity of $H$ and the chord between zero
and one.

For $\mu=8/3$, keep $2-z$ up to $z=4/5$. The same formulas work
up to $3/4$ because $z\le7/8$. Between $3/4$ and $4/5$,
$(1-z/2)H(z)\le5/6<(8/3)(1-(4/5)^2)$. At $z\ge4/5$ the actual
missing fraction $w$ at each opposite vertex satisfies
$w\le2/5\le1-\sqrt{1-z^2}$. In the first trim branch the excess
outside the selected fraction is at most $z-w-\sqrt{z^2-2w+w^2}$.
For $w>0$ multiplying this by $z/w$ gives
$$
 \frac{2z(1-z)}{z-w+\sqrt{z^2-2w+w^2}}\le 4(1-z),
$$
and the excess is zero at $w=0$. Thus take $d(z)=4(1-z)\le2-z$
here. Then $d(z)H(z)/2=2(1-z)/z\le(8/3)(1-z^2)$.
This only refines the opposite error in rank equation (3). The
own-side fill debit in (2a) uses its original trim throughout.

**First orientation.** Keep the correction $f$ and $M(u)$ in the
proof of rank equation (7). Set
$$
 W(u)=\begin{cases}
 u+\frac58(M(u)-u),&0\le u\le1/4,\\
 M(u),&1/4<u\le1 .
 \end{cases}
$$
The cost on the right of that equation decreases by at least
$$
               2\mu\min(a^2,b^2)D\int W(u)v^2\,du .             \tag{8}
$$
Indeed, for the corrected $T_A$ one still has $T_A\le P_a y$.
For $u\le1/4$ one has
$yT_A\le abD[d(v)u+2(M(u)-u)]$ by keeping the improved multiplier
on the raw excess and using $yf\le8bD/a$ on the nonnegative correction.
For $u>1/4$, $yT_A\le abD\,d(v)M(u)$ by the original
$T_A\le(P_a/w_a)E_A$ in the middle and the zero correction in the tail.
Insert these two estimates into rank (5). Compared with the original
$2H_0M(u)$ the savings per unit of $a^2D\min(1,G_b/P_a)du$
are at least $2\mu W(u)v^2$ by (7) and $(5/8)\mu\le5/3$.
The orientation factor times $a^2$ is at least $\min(a^2,b^2)$.

For later use,
$$
             \int_z^1 W(u)\,du\ge\int_z^1 u\,du\quad(0\le z\le1).
                                                                    \tag{9}
$$
Indeed $W-u$ is nonnegative up to $1/4$, nonpositive on the
next half and zero thereafter. Also
$$
 \int_0^1 W=1/32+(5/8)(11/96-1/32)+3\log(3)/16+7/32>1/2,
$$
using $\log(3)>13/12$ from the first two terms of the positive series
$2\operatorname{arctanh}(1/2)$. This proves (9) on every suffix.

**Other orientation.** Suppose first $r\le1$. On the $B$ moves
before $v=r$ keep the geometric mean estimate from the imbalance
proof, costing at most $2r-2r^2/3$ in units of $b^2D$.
For $v\ge r$ we have $u\ge r$ by the original orientation.
The late upper bound from rank (5), in the same units, integrates
$$
  2v\,d(u)H(u)/2
  \ \times\begin{cases}
 m,&v\le3/4,\\
 1,&v>3/4,
 \end{cases}
 \qquad m=\min(1,a^2/b^2).
$$
This expression is affine in $m$, so decompose the bound into its
values at zero and one. At zero the entire $B$ cost including the
early part is at most $3/2$ by the original imbalance proof
($d(u)\le2-u$). At one it is bounded by
$$
        2r-2r^2/3+H_0(1-r^2)-2\mu\int_{v\ge r}v u^2\,dv .         \tag{10}
$$
In particular the last integral in whole units has prefactor
$2\mu m b^2D=2\mu\min(a^2,b^2)D$, matching (8).

Since $v^2$ is nonnegative and nondecreasing along the $A$ clock,
(9) gives $\int W(u)v^2du\ge\int u v^2du$ by integration over
superlevel sets. Furthermore
$$
 2\int u v^2du+2\int_{v\ge r}v u^2dv
 \ge \int d[u^2(v^2-r^2)_+]=1-r^2 .
$$
Both integrals are along the actual path with the same labels.
This calculation includes flat pieces of either clock. Combining
(8) and (10) gives the deduction (6) relative to the previous
$m=1$ bound $H_0$, with the $m=0$ bound unchanged. For $r>1$ the
entire $B$ cost is at most $4/(3r)$, so the same interpolation
gives a deduction of at least $4/3$ at one. The old interpolation
$3(1-m)/2+(8/3)m$ is exactly the one used for the universal
$\zeta=1.27$ after combining orientations. No $\zeta=1.60$ is
used in this extension.

## 2. Apply the discount after peeling

Use the [annulus notation and proof](../../ANNULI.md), restoring $a$
as the target split. For the old tests below we repeat that calculation
unchanged. For the four new tests make only the following changes.

* For each edit interval $[l,u]$ fix $K=\max(.14+u/20,.85u)$.
  Use $d=u^2/N$. With $Z_0=3d$ compute $A_j=1-K-2Z_j/K$
  and $Z_{j+1}=d/A_j$ for $0\le j\le4$.
  All $A_j>1/2$. Put $A=A_4,Z=Z_5,c_-=1-Z/K$.
  For the dense test only, $h\ge.1945$ implies
  $s\le g(\sqrt{.25-.1945+3d}-(.5-U))+3d$ by the auxiliary
  minimum cut, since its capacity is at least $.1945-3d$.
  The script checks the upper distance argument is at least $.5-L$
  and at most $.5$ with $[L,U]=[.432584,.432585]$. Skip a row
  only when $l$ exceeds this upper bound.
* On a core split interval $[x,y]$, use $t_0,t_1$ from the annulus
  proof. Keep $P=1-x$ as the multiplier on $e$ in (3), except if
  $y\le L$ and $t_0\ge(1-x)Z/K$. Then put all deleted mass on the
  smaller side and move $z=t-(1-p)e\ge0$ retained mass to that side,
  where $t=a-p$. This is feasible since the final side has size $a$.
  Thus
  $$
    s\le D+z(c-z)+ce+e^2/2
      =D+g(t)+[p+(1-2p)t]e+[g(p)-1/2]e^2.
  $$
  Use $P=y+(1-2x)t_1$ in this case. Skip a cell if
  $l>g(t_1)+Z\max(1,P/K)$.
* In the gap quotient, $R''\le-2/3$ by the
  [curvature theorem](../../../effective-local-radius/SPLIT_CURVATURE.md).
  On either side of $a$ the chord lower bound can therefore be
  increased by one third of the product of the distances to its
  endpoints. Use
  $$
    r_0=\begin{cases}
     .23367+.00122x/U+x t_0/3,& y\le L,\\
     .23489-.345t_1+t_0(.5-y)/3,& y>L .
    \end{cases}
  $$
  Put $r=\max(.23489,r_0/(1-t_0)^2)$ as before. On cells straddling
  the target enclosure $t_0=0$ so (E) alone suffices.
* In the rank deduction take $\mu=8/3$ if $K<(2/5)c_-x$,
  otherwise $13/6$. Indeed absolute mismatch degree in the core
  is at most $K$, and either opposite side has mass at least $c_-x$.
  The squared rank threshold in (6) is at most
  $8Z/(c_-^2g(x))$. Take its square root rounded up, clipped to
  $\min\{1,1/(10/3-\mu)\}$ (take this clip directly at $x=0$).
  This minimizes the quadratic in (6) on $[0,1]$. Its value there
  is at most $4/3$, so the clipped evaluation gives a valid lower
  deduction $\lambda$ even beyond rank threshold one. Use
  $J'(p)=J(p)-\lambda p^2$ in the cost of a core hole.
  The adjusted quadratic is convex and greater than $1/2$ throughout,
  as verified from $\lambda\le8/3$ and the minimum of $J$. Thus
  $C=\max(J'(x),J'(y))+Z$ suffices for all remaining mismatches.

The resulting lower coefficient of $s^2$ on the cell is
$$
 \min\left(r-\frac{C+2ur}{NA},
           r-\frac{.15843+2Pur+4u^2r}{KNA}\right).
$$
This uses the same single budget $D+Ke\le\sigma/A$ on both types
of expenditure. The grid is closed, with side $1/200$. All operations
in [the independent checker](verify.py) use exact rational arithmetic,
with square root upper bounds $(1+\lfloor10^9\sqrt z\rfloor)/10^9$.
The original finite corrections and the closed-limit argument apply
unchanged, choosing $K$ from the limiting edit before taking a
subsequence of core parameters. The improved trim is selected by
a strict test on the lower core size. It therefore applies to all
sufficiently late finite graphs in the limiting argument as well.

**Nonempty extension.** Take a complete biclique of masses $.48,y$
with the rest isolated. Every vertex has degree at most $y$, so
selecting $a$ inside the $.48$ class realizes the largest crossing
mass $ay$. Thus $s=h+g(a)-2ay$, $h=.48y$ and
$\sigma=h(.52-y)$. For $y=.519$ the ratio $\sigma/s^2$ is strictly
between $5/44$ and $4/29$. For $y=.5188$ it is strictly between
$4/29$ and $2/13$. Both have $h>.1945$, $V>4\cdot10^{-11}$ and
$\sigma<.040900$. The exact checks below use that the displayed
$s$ decreases in $a$. This exhibits realizable parameters where the
new tests apply. Other special-family tests may also exclude them.

## 3. L1 checks and scope

J1-20261214-2137-Q-relief. Reviewed the local checkout at
**e02bfead6f00f03b0db98f5f36fe38df9dcf72a4**, with the J1.3
comparison and verifier from **0c4998d7e813ea428617aa60ba1e0bfcc24ddd91**.
The shared earlier comparison input is
**7c808e7b14b8a871d38a402dc5da35abd0d16cc6**. The new proof uses
the later [rank argument](../../ranks/README.md) directly.

| Dependency | Review |
|---|---|
| Original J1.3 analytic steps and replay | PASS |
| New and old closed-cell arithmetic | PASS, computationally certified |
| Fractional edit, nearest rounding and finite score allowance | PASS |
| [H1 normalization](https://github.com/qsc032376-hash/flag-persistence-research/blob/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1/MIDDLE.md) | PASS. Same masses and clocks. Its pivot $D$ counts holes only, while our $D$ also includes remaining internal originals. |
| [Betti bridge §3](../../../BETTI_BRIDGE.md) | PASS for the limiting full-free-graph interface only |
| Lean verification and independent replay of the comparison PR 19 | NOT RUN |
| Uniform gap above $2s^2/13$ on the entire residual domain | OPEN |

**Audit notes.** The pivot mean discrepancies are $\sigma$ and
$2\sigma$ because a neighborhood is independent and its expected
crossing mass is $\int f^2$. This yields the auxiliary minimum
$E\le3\sigma$. In [the deletion proof](../../ANNULI.md) each later
incident mismatch $m_j$ is included in exactly $j$ previous residual
discrepancies. The sum over deleted roots therefore subtracts
$eD+\sum_j j m_j/n^2$, counting each one-edge triple at its first
deletion or wholly in the remaining core. Expanding the lower bound
in (2) there gives the dropped nonnegative $2eD+Ke^2$. The one
shared constraint $D+Ke\le\sigma/A$ is used via the worse of the
two unit rates. All divisions have positive denominators, including
at $s=0$.

For rank costs the own error and provisional fill debit are combined
once at each missing pair by (2a) in the rank proof. Its derivative
in the positive debit region is at least $S-2ab$. In the two opposite
directions the correction (6) of that proof spends the second primitive
only before $v=r$. After that crossing both clocks have reached the
threshold, which justifies retaining the late factor in (10).
Deleting vertices preserves all successful comparisons whose labels
remain. On 2, 3, 4 distinct labels the caps are respectively 1, 1, 2
by the diagonal event, the closing triangle and the matching/star
argument. The polynomial $T$ of J1.3 has
$\Delta[v^4-12T(v)]=12v^2-10v+1>0$ on nonnegative integers. Thus
deleted labels cost at most $(1-c^4)/12$ including repeated labels.
The only remaining finite cost is at most
$c^4 h_{\rm core}/(2(cn)^2)\le1/(8n^2)$ by Mantel.

At fixed integral side size the fractional optimum rounds integrally
since the crossing objective is convex along pair transfers. Nesting
then costs at most $1/(2n)$ for nearest rounding, $1/n$ for floor.
Use the rounded distance minus the corresponding allowance, clipped
at zero, **both** in the hypothesis and in the penalty. The Betti
comparison uses stable sorting of all free births and representative
sampling. Degree-square and prescribed edit are continuous at the
limiting free graph. Hence the limiting bound on designated scores
applies to the normalized Betti sum with its inversion penalty,
uniformly in the field. No $1/(8n^2)$ sampling error for Betti
persistence is asserted, and an arbitrary designated prefix cannot
replace the full free graph in that application.

**Reproduction.** From this directory both commands ran with exit 0.

~~~
(cd ../.. && python3 -BS replay.py --with-curvature) > upstream.log
python3 -BS verify.py > replay.log
~~~

[Upstream replay](upstream.log) includes all seven deterministic J1
checks and the curvature certificate. [Independent replay](replay.log)
recomputes the old two minimum floors and all four new grids, without
importing any earlier checker. The original downward-rounded margins
are exactly $.101246901-.101=.000246901$ and
$.006144840-.006=.000144840$. The continuous rank argument is analytical.
