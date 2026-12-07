# Independent audit of LIII–LVI

The three prescribed local exclusions reproduce exactly. Each compares the edge density of a suffix state with a threshold, subject to a specified support box, cross-omission budget, and live-mass threshold. The witnesses that separate successive relaxations are feasible points of those relaxations. Their graph realizability is unnecessary and has not been proved. These exclusions alone give no loss integrated over every filtration.

## Reproduction and status

The executable `audit_local.py` reads two raw lists of binary paths and prices, and one JSON certificate. It imports no upstream code. It constructs the objective by adding two side contributions, builds constraint rows from signed subsets, recomputes the feasible witnesses at the centers, validates the prices, and evaluates each terminal bound using `Fraction`. It decodes every path separately. Prefix freedom and the exact Kraft sum of one certify completeness because refining to the maximum word length gives a disjoint cover of all words of that length. Applying the deterministic bisections thus covers the closed geometric root, allowing overlaps on boundaries. The original drivers, LIII finite JavaScript checker and two finite C++ checkers were also executed. Their output and the independently computed bounds are in `audit_local.log`.

| Result | Status | Scope |
|---|---|---|
| LIII joint simplex, old/new separation | Independently verified | Fixed couplings and support point. Old quadratic feasible value $3601/10000$ exceeds new upper $7043/20000$ by $159/20000$. |
| LIV joint nine-form relaxation and its certificate | Independently verified | 22 leaves covering one three-dimensional support box. Both one-sided center witnesses exceed the threshold. |
| LV perspective penalty and tangent certificate | Independently verified | One support box, with one fixed set of prices. The exact quadratic center witness exceeds the threshold. |
| LVI omission-hull lemma, interior separation and branch certificate | Independently verified | 71 leaves cover both internal omission parameters, including endpoints, inside one outer support box. |
| LIII, LV and LVI finite checks | Independently rerun | Counts below. These enumerate states and cuts and test inequalities. |
| Larger LV/LVI support boxes or arbitrary supports | Incomplete | No universal certificate supplied by these local phases. LVI controls of half-width $1/5000,1/2000$ exceed the threshold with the supplied prices. |
| Discovery-screen frequency counts | Computationally unreproduced in this audit | Random and refined LP searches did not enter any implication audited here. |
| A global constant deduced from these local boxes alone | Incomplete | Such a deduction requires coverage of the supports of arbitrary candidate extremizers. Individual successes do not provide it. The separate LII global audit addresses a different certificate. |

From the repository root run

```sh
python3 -B -S workstreams/junqi/global-structural-theory/audit_local.py
python3 -B -S lean/FlagPersistenceLean-LIII/witness.py
node lean/FlagPersistenceLean-LIII/verify.js
for phase in LIV LV LVI; do
    python3 -B -S "lean/FlagPersistenceLean-$phase/replay.py"
done
for phase in LV LVI; do
    g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined \
        "lean/FlagPersistenceLean-$phase/verify.cpp" -o "/tmp/junqi-local-$phase"
    "/tmp/junqi-local-$phase"
done
```

Both sanitizer runs finished without undefined-behavior diagnostics. Python integers in the independent certificates have unbounded precision. The C++ masks have at most 15 bits. The LVI comparison that involves products of squared dyadic denominators casts to signed 128-bit arithmetic before the multiplication chain. At grid denominator 1024 all its products are bounded by $(2\cdot1024^2)^2\,6^4<2^{53}$. The exact checks use integers. Floating point only ranks example gains for output. The LV counts reach 31,070,778 cuts. Its integer inequalities use raw degrees bounded by six and 64-bit products. All mathematical bounds below are combinatorial and independent of the coefficient field.

## Derivation of the local programs

Fix a triangle-free prefix $H$ and a suffix state $J\supseteq H$. A live edge belongs to $H$ and to no triangle of $J$. Fix a cut $A,B$. Normalize vertex counts by $n$, edge counts by $n^2$, and write $a=|A|/n$. Call a vertex good if its live cross degree exceeds its missing cross degree in $J$. Write $X,Y$ for the good sets, and $R=A\setminus X,S=B\setminus Y$. Their masses are $x,y,r,s$. The certified boxes all have $x,y>0$. The four blocks have order $XY,RY,XS,RS$. Use $d_i,l_i,m_i$ for their missing mass, live mass and area.

Adjacent vertices $v,v'$ on the same side satisfy $l(v)\le m(v')$ and $l(v')\le m(v)$. Indeed a live cross neighbor of either cannot be present at the other. Thus neither $X$ nor $Y$ contains an internal edge. Each block obeys $d_i,l_i\ge0,\ d_i+l_i\le m_i$. The six shared inequalities are the external hypotheses $\sum d\le D,\ \sum l\ge L$, the bad-set sums $l_1+l_3\le d_1+d_3,\ l_2+l_3\le d_2+d_3$, and the good-set sums $d_0+d_2\le l_0+l_2,\ d_0+d_1\le l_0+l_1$. The last four follow by summing the defining vertex inequalities.

For $v\in R$, let $k$ be its normalized degree into $X$, and write $m_Y,l_Y,m_S,l_S$ for its missing and live degrees. Every live $XY$ edge from an $X$-neighbor of $v$ ends at a missing $Y$-neighbor of $v$, giving
$$
 l_0\le(x-k)y+k m_Y .
$$
Write $\int_R f=n^{-1}\sum_{v\in R} f(v)$. Three upper bounds for $\int_R k m_Y$ are
$$
 x d_1,\qquad r d_0+x(d_1-l_1+d_3),\qquad
 r(d_0+d_2)+x(d_1+d_3-l_1-l_3).
$$
For the first use $k\le x$. For the second, the rectangle of internal $X$-neighbors versus live $Y$-neighbors is missing, giving $k l_Y\le d_0$. Moreover $(l_Y-m_Y)_+\le m_S$ by badness, hence $\int_R(m_Y-l_Y)_+\le d_1-l_1+d_3$. For the third, $k l_S\le d_2$ by the same rectangle argument. Expand $k m_Y\le k(l_Y+l_S)+x(m_Y+m_S-l_Y-l_S)$, using the bad-set condition and $k\le x$. Integration gives the claim. Applying the same proof with $R,X,Y,S$ exchanged with $S,Y,X,R$ gives the other three choices.

Integrate the display for $l_0$, divide by $y$, and use each of these alternatives to bound $e_J(R,X)/n^2=\int_R k$. Combining these two sides with cross mass $a(1-a)-\sum d_i$ and the diagonal-inclusive internal capacities $r^2/2,s^2/2$ gives nine upper forms $F_{ij}$ for $e(J)/n^2$, $i,j\in\{0,1,2\}$. Explicitly start with
$$
 (1-x^2-y^2)/2-\sum d_i,
$$
then add the following first-side expression and its image under $x\leftrightarrow y,r\leftrightarrow s,1\leftrightarrow2$.
$$
 \frac{x}{y}d_1-\frac r y l_0
 +\mathbf1_{i\ge1}\left(\frac r y d_0+\frac x y(d_3-l_1)\right)
 +\mathbf1_{i=2}\left(\frac r y d_2-\frac x y l_3\right).
$$
The mode indicators select the three bounds above. LIII allows each side a convex combination. An affine function on that product of two triangles attains its minimum at one of the nine pairs for fixed $d,l$.

For disjoint sets of masses $u,w>0$, put $M=u^2-2e_J(U)/n^2$. For $z\in W$ let $b_z,a_z$ be its missing and live degrees into $U$. Every live $vz$ forces all internal $U$-neighbors of $v$ missing at $z$. With $k_U(v)$ its normalized internal degree, summing this fact gives
$$
 wM\ \ge \int_U l_W(v)(u-k_U(v))\ \ge \int_W a_z(u-b_z)
 \ \ge u\int_W\frac{a_z^2}{a_z+b_z}\ \ge \frac{u l^2}{l+d}.
$$
The pointwise step reduces to $a_z b_z(u-a_z-b_z)\ge0$. The last step is weighted Cauchy–Schwarz, with zero terms omitted. The difference between the final lower bound and $u(l-d)+d^2/w$ is $d^2(u/(l+d)-1/w)\ge0$, interpreted by continuity at the origin.

Subtracting $M/2$ for each side now explains all internal penalties. LIII/LIV use the weaker quadratic expression with $U,W=R,Y$ and $S,X$. Its affine correction on the first side is $r(d_1-l_1)/(2y)$ and its negative square is $-d_1^2/(2y^2)$, with the side-exchanged versions on the second. LV takes the maximum of the three stronger perspective bounds per side over the opposite good set, bad set and full side. They refer to the same $M$, so their maximum is valid. Any convex combination with total weight at most one is valid after including zero. For $h=u/(2w)$, the tangent
$$
 h\frac{l^2}{l+d}\ge h\big((2\alpha-\alpha^2)l-\alpha^2d\big)
$$
follows by completing the square. An interval lower bound for $h$ can be applied **before** taking this tangent, since $l^2/(l+d)\ge0$. This supplies the correct sign even for a negative tangent.

For LVI, a witness in $W$ with live degree $a_z$ and missing degree $b_z$ forces every ordered pair of one live and one present neighbor in $U$ missing internally, in both directions. The overlap has size $a_z^2$, including the diagonal, hence $M\ge 2a_z(u-b_z)-a_z^2\ge a_z^2$. Set $t=\sqrt M/u,A=a_z/u,B=b_z/u$. For $0<t<1$, every local point satisfies $0\le A\le t, A+B\le1$, with $B\ge 1-(t^2+A^2)/(2A)$ for $A>0$. This lower curve is concave and increases from zero at $A_0=1-\sqrt{1-t^2}$ to $1-t$ at $A=t$. Its chord is a lower bound there. Consequently the convex hull is the quadrilateral with vertices $(0,0),(A_0,0),(t,1-t),(0,1)$, since these four points satisfy the original conditions. At $t=0$ one must have $A=0$. At $t=1$ the entire simplex is allowed. This is exactness of the hull of necessary local conditions. No realization of every convex combination by a common graph is required.

Averaging yields $p=l/(uw),q=d/(uw)$ in that hull. For $t=2k/(1+k^2),\ k<1$, its lower chord reads
$$
 p\le\frac{2k^2}{1+k^2}+\frac{2k}{1-k}q .
$$
The right side is increasing in $k$ for $q\ge0$. Hence on a closed $k$-interval use its **upper** endpoint in the chord and **lower** endpoint in the subtracted $u^2t^2/2$. The chord is omitted at upper endpoint one. The minimum hull-compatible $t^2$ improves on the LV bound $p^2/(p+q)$ wherever $p>0, p+q<1$. Indeed $p^2/(p+q)$ is convex on the simplex, attains $t^2$ at $(t,1-t)$, and is strictly smaller at all three other vertices when $0<t<1$. Indeed $A_0<t^2$ there. When $t=1$ and $p+q<1$, the same strict inequality follows directly.

For all three programs form a convex combination of the affine bounds, subtract the certified penalties, and add a nonnegative multiple of each slack $b-Az$ in the shared or chord inequalities. With signed coefficients $c_d,c_l$, a remaining block has maximum $m_i\max(0,c_{d_i},c_{l_i})$. For a closed support box we enlarge each block capacity, bound positive coefficient contributions above and negative magnitudes below, and bound each chord capacity above. Only the two distinct internal omissions are subtracted. These operations give weak duality for any exact prices. Where exact duality of the quadratic *relaxation* is asserted, take a maximizer on the compact feasible $d,l$-polytope with lifted $t=\min F_{ij}$. Concavity of the objective $t-P_2$ and optimality on feasible segments imply its tangent affine function is also maximized there. Linear-programming strong duality for that tangent then gives the form weights summing to one and the nonnegative constraint prices. Exact duality is unnecessary for the three numerical upper certificates.

## Exact numerical conclusions

Write $T(v)=(v^4-v^2+2v)/(2(1+v^2)^2)$ and $E(v)=v/(1+v^2)^2$. On the intervals used here $v>1$. The derivatives are $T'(v)=(v-1)(3v^2-1)/(1+v^2)^3>0$ and $E'(v)=(1-3v^2)/(1+v^2)^3<0$. Consider the hypotheses $e(J)/n^2\ge T(v),\ \sum d\le D,\ \sum l\ge E(v)-I-g$. Assuming an original internal live upper bound $I$, a hypothetical total original live mass at least $E(v)-g$ implies the cross-live hypothesis. Exclusion throughout a specified box follows by using $T(v_0)$ and $L=E(v_1)-I-g$ and checking a strict upper less than $T(v_0)$. Deriving any actual uniform value of $I$ for a class of filtrations is a separate step.

| Phase | Center $(a,x,y)$ | Half-width | Interval for $v$ | $D,I,g$ | Certified upper versus threshold |
|---|---|---:|---|---|---|
| LIV | $(.5,.27,.26)$ | .0004 | $[3.05,3.05005]$ | $.007,.001,.00011$ | $83338688387562956368520351502827/212295581839078050012500000000000 < 13333441/33965282$ |
| LV | $(.46,.43,.14)$ | .0002 | $[2.5,2.50005]$ | $.009,.001,.005$ | $83093724343600593326067580679692953903/231240486954410698827494000000000000000 < 605/1682$ |
| LVI | $(.5,.3,.1)$ | .0001 | $[3,3.0001]$ | $.01,.001,.001$ | $453309674335716982954616076051773877025890346280971616887/1165018558014393493194943775392739223687399000000000000000 < 39/100$ |

At the centers the respective old feasible values are $2527316072916223/6437779550280000$ and $31241342527873/79478759880000$ for LIV's two unilateral objectives, $12571633321833/34877766980000$ for LV's nine-form quadratic predecessor, and $119/300$ for LVI's full perspective predecessor. Every old value strictly exceeds its corresponding threshold. LVI's center upper was $15635273651658067589748734711/40298577852923516035000000000$. Each of the three box bounds and every old witness recomputed exactly as reported.

For LIII the finite checker encountered 433 nonempty labeled triangle-free prefixes through $n=5$, 42,734 suffix states, and 636,218 cuts, including 25,949 cuts with both good sets nonempty. Each such cut underwent eight dual checks. The LV/LVI enumerations also included $n=6$ prefixes with at least six edges, reaching 2,768 graphs, 1,024,494 suffix states, 31,070,778 cuts and 5,150,120 nonempty block checks. LVI counted 10,125,568 pointwise checks, with 736,320 blocks having a dyadically certified strict improvement. These counts include labeled duplications and repeated cuts of a suffix state. The exact proofs and rational box certificates supply the statements for arbitrary $n$.
