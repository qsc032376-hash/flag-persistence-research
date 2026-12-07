# Global lifetime bound, Phases XLVI through LII

**Independently verified.** For the unrestricted all-fields asymptotic degree-one persistence constant the Phase LII bound is
\[
 C_*\le U_{52}=\frac1{48}+\frac{\pi}{128}-\frac{2118657}{125000000000}
       =0.04536007668350359\ldots .
\]
Two runs are distinguished below. The full original search reproduced 252,119,258 visited boxes across nine deficit thresholds. An independently written checker regenerated certificates for all 81 credited time bins using 11,235,874 boxes and independently recomputed the repair and integration. The mathematical input includes a published extremal graph theorem. This is an exact computer-assisted proof. For the later local certificates see [the separate audit](LOCAL_CERTIFICATE_AUDIT.md).

## Static comparison

Use units of \(n\) for vertices and \(n^2\) for edges, including time. For a triangle-free prefix with density \(h\), let \(L(t)\) be the density of its original edges still present and in no triangle. Before the prefix ends use the installed original edges. Then \(L(t)\le h\). At all times \(L(t)\) is bounded by the density of all nontriangular edges in the current graph.

Gruslys and Letzter, Theorem 3, gives for every sufficiently large graph a graph on the same number of vertices with at least as many edges and nontriangular edges, consisting of a clique of size \(a n\) and independent sets of sizes \(b n,c n\), with all \(AB,BC\) edges. For time strictly above \(1/4\), a witness with at least as many edges cannot have a clique of size zero or one, as either case produces a bipartite graph. Thus exactly its \(BC\) edges are nontriangular. Dropping the negative diagonal correction in the clique yields the upper envelope at time \(t>1/4\)
\[
 E(t)=\max\{bc:a+b+c=1,\quad a^2/2+b(1-b)\ge t,\quad a,b,c\ge0\}.
\]
Use \(E(t)=t\) up to \(1/4\). Theorem 2 in the same source also suffices, with an additive \(3/(2n)\) allowance above the threshold. [Gruslys–Letzter, original statement, pp. 3–4](https://arxiv.org/abs/1605.00528)

At fixed \(b\), the least feasible \(a\) equals \(\sqrt{2(t-b+b^2)}\), with \(0\le b\le\sqrt{1-2t}\). For \(1/4<t<1/2\) the objective is positive in the interior and zero at the endpoints. Setting its derivative to zero gives \((1-2b)(1+b/a)=a\). With \(u=1+a/b\), this gives \((a,b,c)=(u(u-1),u,1)/(1+u^2)\). Hence
\[
 T(u)=\frac{u^4-u^2+2u}{2(1+u^2)^2},\qquad
 E(T(u))=\frac{u}{(1+u^2)^2}.
\]
Here \(T'(u)=(u-1)(3u^2-1)/(1+u^2)^3>0\) for \(u>1\), and \(T(1)=1/4, T(\infty)=1/2\). This proves uniqueness of the stationary point. The envelope decreases strictly past \(1/4\). An antiderivative of \(E(T(u))T'(u)\), verified by differentiating, is
\[
 \frac{3u^7+11u^5-43u^3+48u^2-3u}{96(1+u^2)^4}
 +\frac{\arctan u}{32}.
\]
Evaluation at \(1,\infty\) and addition of the first triangular area \(1/32\) give \(1/48+\pi/128\).

## Cut repair

Write \(d=1/4-h\), and certify simultaneously all \(d\le\delta\) at each listed threshold. For \(A=N_H(v)\) of a vertex of maximum degree, set \(a=|A|/n=1/2+s\), \(b=1-a\). This \(A\) is independent. With internal edge density \(i\) in \(B\), summing degrees in \(B\) gives \(h+i\le ab\), and maximum degree gives \(a\ge2h\). Missing cross mass \(D\) is at most \(2(\delta-s^2)\). Mark \(z n\) vertices in \(B\) missing at least half of \(A\). The others are independent since two adjacent vertices have disjoint neighborhoods in \(A\). The unmarked sets miss at most \(D-az/2\) across. The two unmarked neighborhoods of any marked vertex have product at most that omission mass, by triangle-freeness. Assign it to its smaller neighborhood's side. Mantel bounds pairs among all marked vertices that are edges by \(z^2n^2/4\). A valid new internal density bound is therefore \(z\sqrt{D-az/2}+z^2/4\), where \(z\le2D/a\).

Given any cut with at most \(I\) internal mass, write \(e=\delta+I\). Exactly \(D+s^2\le e\). Mark on *both* sides the vertices missing at least half the opposite side and let their masses be \(z/2+w,z/2-w\). Both unmarked sets are independent. Subtract the marked omission incidences, restoring the possible double count, to obtain
\[
 D_g\le e-z/4+z^2/4-3s^2/4-(w-s/2)^2.
\]
Also \(z\le4e/(1/2-\sqrt e)\) by summing the missing incidences. The checked range makes this at most \(1/2\), so \(D_g\ge0\) selects the small root \(z\le(1-\sqrt{1-16e})/2\). Reassignment as above costs at most \(z\sqrt{e-z/4+z^2/4}+z^2/4\). Iterate eight times retaining the better cut. The supplied Python checker verifies all branch conditions and obtains the original repair upper bounds via a 32-cell interval partition in \(|s|\), and 200-cell one-variable upper sums. The first radicand decreases on its feasible interval and the second on \([0,1/2]\). Use left endpoints inside radicals, right endpoints outside, and exact integer brackets for square roots. This yields an existential cut for each allowed prefix. No maximality of the cut is needed. [XLVI](../../../lean/FlagPersistenceLean-XLVI/README-XLVI.md)

## Suffix inequality and coefficient audit

For the repaired cut and an arbitrary later graph, write \(X\subset A,Y\subset B\) for vertices whose live original cross degree exceeds their current missing cross degree. An internal edge forces the live neighbors of each endpoint to be missing neighbors at the other. Thus both \(X,Y\) are independent. Relabel the sides to make \(x\ge y\), use \(R_0=A\setminus X,S=B\setminus Y\) of masses \(r,s\), and let \(d_i,l_i\) be missing and live masses on \(XY,R_0Y,XS,R_0S\) in that order. Put \(L_c=\sum l_i\), \(D=\sum d_i\). Then \(l_1+l_3\le d_1+d_3,\ l_2+l_3\le d_2+d_3\), and
\[
 L_c\le xy-d_0+d_1+d_2+2d_3.
\]
In all potentially surviving boxes \(L_c>2D\), so \(xy>0\). Write \(K=r/y+s/x\), \(A_0=r/(2y), B_0=s/(2x), c=x/y, c'=y/x\).

For completeness, summing over live \(R_0Y\) pairs shows
\(\int_{R_0} l_Y(v)\deg_{R_0}(v)\le\int_Y l_{R_0}(w)m_{R_0}(w)\le r d_1-d_1^2/y\).
Degrees here are normalized and integrals divide the vertex sum by \(n\). The first inequality counts missing neighbors forced at a live edge, and the second uses \(l_{R_0}\le r-m_{R_0}\) and Cauchy–Schwarz. Since \(l_Y\le y\), the internal \(R_0\)-edge mass is at most
\(r^2/2-r(l_1-d_1)/(2y)-d_1^2/(2y^2)\). The same argument applies on \(S\).

For \(v\in R_0\) put \(k=\deg_X(v)\). Its \(X\)-neighbors and live \(Y\)-neighbors induce a missing rectangle, giving \(k l_Y(v)\le d_0\), and likewise \(k l_S(v)\le d_2\). Count live \(XY\) pairs to get \(l_0\le(x-k)y+k m_Y(v)\). In bounding the integral of the last term, three valid bounds on \(\int_{R_0}k m_Y\) are
\[
 x d_1,\qquad r d_0+x(d_1-l_1+d_3),\qquad
 r(d_0+d_2)+x(d_1+d_3-l_1-l_3).
\]
The second uses \((l_Y-m_Y)_+\le m_S\). For the third use \(m_Y\le l_Y+l_S+(m_Y+m_S-l_Y-l_S)\) with the final bracket nonnegative, and the preceding missing rectangles. On \(S\) use the first bound with sides exchanged.

With \(P=d_1^2/(2y^2)+d_2^2/(2x^2)\) and \(b_0=(1-x^2-y^2)/2\), adding internal and present cross edges first gives
\[
 t\le b_0-K l_0+c d_1+c'd_2-D-A_0(l_1-d_1)-B_0(l_2-d_2)-P.
\]
For \(0\le\tau\le1\), let \(\beta=\min(c,K/2+\tau B_0)\), \(\gamma=(\beta-K/2)_+\). Replace the first integral estimate by the convex combination with weights \(1-\beta/c,(\beta-\gamma)/c,\gamma/c\). The added terms are \(-\beta l_1-\gamma l_3+\beta(r/x)d_0+\gamma(r/x)d_2+\beta d_3\). Write \(l_0=L_c-l_1-l_2-l_3\) and use the two bad-support inequalities. The multipliers on \(l_1,l_2\) are nonnegative, and the residual \(l_3\) coefficient is \(-K/2+\beta-\gamma\le0\). This yields
\[
 t\le b_0-KL_c+\sum C_i d_i-P,
\quad C_0=K-1,\quad C_1=\max(K/2+c-1-\tau B_0,K-1),
\]
with \(C_2=K+c'-1+\tau B_0 r/x, C_3=3K/2-1\) usable upper coefficients. For the older family, put the full coupling weight on the second estimate. Increase the multiplier on \(l_2+l_3\) by \(\gamma\) to absorb the possible positive residual on \(l_3\). This gives \(C_2=K+c'-1+\tau B_0, C_3=3K/2-1+\tau B_0\). Both families are valid separately for each state. [XLVIII](../../../lean/FlagPersistenceLean-XLVIII/README-XLVIII.md) · [XLIX](../../../lean/FlagPersistenceLean-XLIX/README-XLIX.md) · [L](../../../lean/FlagPersistenceLean-L/README-L.md) · [LI](../../../lean/FlagPersistenceLean-LI/README-LI.md)

If \(L_c\ge L\), add \(\eta(xy-L_c-d_0+d_1+d_2+2d_3)\) with \(\eta\ge0\), and use \(-d_1^2/(2y^2)\le-\theta d_1+\theta^2 y^2/2\). Discard the second square. The bound becomes
\[
 b_0-KL+\eta(xy-L)+\theta^2 y^2/2+
 \max\{\langle w,z\rangle:0\le z_i\le m_i,\ \sum z_i\le D_0\},
\quad w=(C_0-\eta,C_1+\eta-\theta,C_2+\eta,C_3+2\eta)
\]
where \(m=(xy,ry,xs,rs)\) and \(D_0\) bounds actual omissions. Sorting positive weights and filling in descending order is exact: any mass on a smaller weight can be moved to a larger unsaturated weight, and omitting negative weights preserves feasibility. For each fixed feasible allocation, the \(K\) slopes of the positive coefficient terms are at most \(3/2\). Thus their joint expression with \(-KL\) decreases in \(K\) when \(L>2D_0\). This justifies substituting the same lower endpoint in **every** occurrence before maximizing. Substituting a lower endpoint in the positive terms individually without this argument would be invalid. [LII](../../../lean/FlagPersistenceLean-LII/README-LII.md)

## Time, boxes, and integer bounds

For a proposed cap \(V\) on total live mass, the threshold on the cross mass is \(L=V-I\). Indeed at most \(I\) original internal mass can survive. The repaired cut satisfies \(|a-1/2|\le\sqrt{\delta+I}\); after the prefix only edges are added, so its current missing mass satisfies \(D\le\delta+I-(a-1/2)^2\). Partition the full allowed \(a\) interval into 64 closed cells \([a_l,a_u]\). Subtract a downward-rounded minimum square on the cell. For support rectangles start with \(x\le a_u,y\le1-a_l\) and the lower endpoints implied by \(xy\ge L-2D_0\). Shrinking \(y_u\) to \(x_u\) preserves all states. Empty rectangles, insufficient upper product, or lower-endpoint sum exceeding one may be discarded. The only other successful exits in the independent program certify its upper density strictly below the lower endpoint of the time query. Splits at the same midpoint on both children cover every point, including grid faces. Depth or budget exhaustion invalidates the query. A search failure has no weight in either integral.

For \(x\ge y\), the expression \((a-x)/y+(1-a-y)/x\) increases with \(a\). For fixed \(x,y\) it is minimized at the smallest feasible \(a\ge\max(a_l,x)\). If \(x_u\le a_l\), evaluate this lower bound at \(a_l,x_u,y_u\) using monotonicity in both supported variables (the input numerators are nonnegative). Otherwise use \(\max(0,(1-x_u-y_u)/x_u)\). For this last step the decreasing function \((1-y)/x-1\) is the value at the relaxed choice \(a=x\). Bound \(c\) by \(x_u/y_l\), \(c'\) by \(\min(1,y_u/x_l)\) and \(B_0\) between \((1-a_u-y_u)_+/(2x_u)\) and \((1-a_l-y_l)/(2x_l)\). Bound \(r,s\) above by \(a_u-x_l,1-a_l-y_l\), and round all four cap products upward. Use the upper endpoint of \(B_0\) in costs, the lower endpoint in the discount. The \(C_1\) maximum in the independent program keeps both branches through pricing. In the original coarse tests the competing \(C_2\) branch covers the alternative \(K-1\), including the common \(+\eta\) shift. All selected multipliers are feasible, regardless of optimality.

The independent checker uses integer scale \(R=10^9\) and separates the possibly signed \(\eta(xy-L)\) contribution from the nonnegative knapsack. It accumulates the complete linear objective in signed 128-bit units of \(1/(2R^2)\). Rounding the positive tangent upward once yields a conservative comparison. The original uses the ceiling of the signed shift, computed as minus a floor for a negative numerator. Time and cross-live targets are rounded down, allowed defect and split radius up.

Both code paths admit elementary size checks. In the original nine full grids \(D_0<.007, L>.021, a_u,1-a_l<.59\), in real units. For all independent queries the checker enforces \(D_0<.009,L>.021\), giving starting positive \(x_l,y_l>.005R\) in integer units after flooring. All ratio bounds are less than \(119R\), except combined products such as \(B_0 r/x\), which are below \(7100R\). In particular signed 64-bit inputs, coefficient sums, grid products in the original split and \(y_u^2\) fit. The independent linear expressions are below \(10^6 R^2\) in absolute value using these elementary bounds. The one dangerous fourth-degree product equals \((\theta_1 y_u)^2\) in the scaled LII knapsack code. The choice \(\theta_1\le\min(100R,\lceil D_0 R^3/y_u^2\rceil)\), with \(D_0\) now in real units and \(y_u\) integer, gives \(\theta_1 y_u\le\sqrt{100D_0}\,R^2+R\). The squared numerator fits signed 128 bits, and its ceiling after division by \(R^2\) fits signed 64 bits. The second tangent is zero in all executed queries. The original older tangent uses scale 1000, with numerator at most \(100000^2 R^2\). Source-level checks and an independently executed undefined-behavior-sanitized build cover the stated input domain.

## Integrating the LII certificate

The prefix loses area \(d^2/2\) against \(E(t)=t\) on \([h,1/4]\). The cap \(h\) gives further loss on \([T(1),T(1.03)]\). Its lower sum uses 300 cells in \(u\), the exact time width, and the positive part of the right-hand envelope minus \(h\). For each credited late interval \([T(u),T(v)]\) the query uses time \(T(u)\) and total-live target \(E(T(v))-g\). Thus the entire interval loses at least \(g(T(v)-T(u))\). For \(d\) between two thresholds, prefix and early use the lower threshold, late uses the upper. At \(d\) above the largest threshold only the first two losses are needed. This covers the entire Mantel range \(0\le d\le1/4\). All credits are on disjoint intervals. For the actual integer time lattice, the sums of continuous functions on each fixed interval converge uniformly in \(h\) (the cap acts by a 1-Lipschitz truncation). The endpoints and the initial or final partial cells give vanishing normalized error. The pre-quarter triangular-area approximation is uniform in its break point by the same argument.

| Upper \(\delta\) | \(10^9 I\) | Bins | Full search boxes | \(10^{12}\) late floor |
|---:|---:|---:|---:|---:|
| .005 | 753557 | 22 | 30518640 | 19244622 |
| .0053 | 832819 | 15 | 29825763 | 9066782 |
| .00545 | 873884 | 12 | 29656597 | 4899758 |
| .0056 | 915913 | 8 | 28112382 | 2226853 |
| .00565 | 930138 | 6 | 27268476 | 1606012 |
| .0057 | 944472 | 6 | 26826340 | 927145 |
| .005725 | 951679 | 5 | 27070025 | 880696 |
| .00575 | 958913 | 4 | 26379916 | 474082 |
| .0058 | 973464 | 3 | 26461119 | 345485 |

The terminal loss is \(.0058^2/2+129256/10^{12}=2118657/125000000000\). All other cases exceed it. The legacy driver's individual `PASS` tests compare the late area alone to \(\delta^2/2\). Only the assembled coverage test establishes the global subtraction. The new checker recomputes areas from actual bin witnesses. [Witnesses](audit_global_bins.json) · [Canonical full search log](audit_global_original.log) · [Independent replay](audit_global_replay.txt)

With \(N=\binom n2\), the all-fields sampling transfer gives
\(Q_n-N(n-1)\le M_n(\mathbb F)\le Q_n+4Nn\lceil\sqrt n\rceil\).
Division by \(n^4\) makes both additive errors uniform and vanishing. Here \(Q_n\) maximizes the original-edge reward over every triangle-free prefix. Transferring a bound for this global quantity avoids any assumption that a fixed prefix realizes a finite optimum over all fields. [Transfer proof, Corollary 4](../TRANSFER.md)

## Stronger bound from the certified upper caps

**New computer-assisted corollary.**
\[
 C_*\le \frac1{48}+\frac{\pi}{128}-\frac{4919043}{250000000000}
       =0.04535734976750359\ldots .
\]
A successful query at \((T(u),V)\) rules out \(L(t)\ge V\) at *every* later suffix state. The variation of \(E\) inside a late bin then supplies additional loss. On any disjoint subinterval \([T(a),T(b)]\) with \(a\ge u\) the loss against the static envelope is at least
\[
 [T(b)-T(a)]\,[E(T(b))-V]_+ .
\]
This follows directly by monotonicity of \(E\) and the certified uniform cap. It remains useful even when \(V\) exceeds the envelope at the far end of the original bin. We keep only the first .020 parameter width after each successful query and use twenty equal parameter subintervals. The supplied driver verifies all caps and proves disjointness before summing. Two rows reuse LII witnesses. The other five use fresh queries based on left-endpoint envelope minus rational gap. Further probes during discovery have no role in the proof.

| Upper \(\delta\) | \(10^9 I\) | Distinct caps | \(10^{12}\) late floor | \(10^{12}\) guaranteed total loss |
|---:|---:|---:|---:|---:|
| .0053 | 832819 | 15 | 20446777 | 20446777 |
| .0056 | 915913 | 8 | 8804131 | 22947695 |
| .00585 | 988123 | 17 | 4466856 | 20263168 |
| .006 | 1032767 | 14 | 2575004 | 19818890 |
| .0061 | 1063091 | 12 | 1533045 | 19676172 |
| .0062 | 1093860 | 10 | 989573 | 19744992 |
| .00625 | 1109411 | 9 | 600359 | 19978314 |
| above .00625 | | | | 19693066 |

The minimum is \(19676172/10^{12}\), an additional subtraction of \(2726916/10^{12}\) from the original LII bound. This refinement estimates a temporal integral. It supplies no classification of extremizing prefixes. [Fresh cap witnesses](audit_global_caps.json) · [Exact driver](audit_global_caps.py) · [Completed run](audit_global_caps_replay.txt)

## Audit ledger and reproduction

| Claim | Audit status |
|---|---|
| XLVI repair and branch conditions in all used rows | Independently verified by the incidence proof and an exact rational implementation |
| XLVII completion-first rectangle formula | Independently verified for the restricted order by the untouched-endpoint count: after \(i\) side edges, at least the least \(t\) with \(\binom t2\ge i\) endpoints are touched (zero at \(i=0\)). Clique growth touching the hole vertices first attains the optimal untouched rectangle for every \(i,j\) simultaneously. The Bellman path only chooses the side interleaving. This result is outside the LII dependency chain. |
| XLVIII–LI inequalities used by LII | Independently verified above |
| Superseded historical global numbers of XLVI, XLVIII, XLIX, L and LI | Their stated upper inequalities follow from the stronger verified bound. Their original numerical runs are computationally unreproduced here. |
| LII projection, coefficient substitution, cap relaxation, final global bound | Independently verified. For the projection, maximizing live mass sets \(l_0=xy-d_0\) in the relaxation. With \(b_i=d_i+d_3\) for \(i=1,2\) and present caps \(p_i\), the remaining optimum is \(\min(b_1+b_2,p_1+b_2,p_2+b_1,p_1+p_2+p_3)\). If either \(b_i\le p_i\), take \(l_3=0,l_i=\min(b_i,p_i)\). Otherwise saturate \(p_1,p_2\), then take the minimum of the three remaining bounds on \(l_3\). The computational argument needs just the first aggregate support inequality. |
| Unrestricted equality \(C_*=B_*\) | Incomplete. The positive interval above \(B_*\) remains. |
| LIV–LVI local claims | See individual statuses in the [local certificate audit](LOCAL_CERTIFICATE_AUDIT.md). |

From this directory, run the two independent drivers with Python 3 and a C++17 GCC compiler supporting signed 128-bit integers. Both programs compile into a temporary directory. Each aborts on an undecided query.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 audit_global.py
PYTHONDONTWRITEBYTECODE=1 python3 audit_global_caps.py
```

For the canonical full replay from the repository root, the following commands leave the source tree clean. The audited LII directory is Git tree `7a75a347a3d818f0f0c05bb2584ab21749d9c35d` on main `bc277fad`. The logged run used GCC 14.2.0, Python 3.12.14 and the original source unchanged.

```sh
auditdir=$(mktemp -d)
cp lean/FlagPersistenceLean-LII/{box.cpp,certify.py,global_check.py,verify.js} "$auditdir/"
cd "$auditdir"
g++ -O3 -std=c++17 -fno-strict-overflow box.cpp -o box
for d in .005 .0053 .00545 .0056 .00565 .0057 .005725 .00575 .0058
do
    python3 certify.py "$d" 64 20
done
python3 global_check.py
node verify.js
```

The graph-enumeration sanity checks and their finite ranges are separate from the rectangle-cover proof. In particular the LII original finite check ends at 433 triangle-free prefix graphs, 42,734 suffix states and 1,660,736 weighted linear-program comparisons through five labeled vertices. [LII finite output](audit_global_original.log) · [XLVII rectangle replay](audit_global_rectangle.log)

The earlier finite validators were also rerun. XLVI checked 8,596,031 cuts through seven vertices. XLVIII and XLIX each checked 31,070,778 cuts in their selected six-vertex range. L checked 207,592 surplus choices through five vertices. For XLVII the 42 exact rectangle cases and the 2,565 completion-first cases reproduce the two original tables. From the repository root, compile and run each C++ source in a temporary directory and execute the two remaining scripts as follows. [XLVI, XLVIII–LI finite logs](audit_global_finite.log)

```sh
tmp=$(mktemp -d)
for phase in XLVI XLVII XLVIII XLIX LI
do
    g++ -O3 -std=c++17 "lean/FlagPersistenceLean-$phase/verify.cpp" -o "$tmp/$phase"
    "$tmp/$phase"
done
node lean/FlagPersistenceLean-L/verify.js
python3 lean/FlagPersistenceLean-XLVII/scan.py
```
