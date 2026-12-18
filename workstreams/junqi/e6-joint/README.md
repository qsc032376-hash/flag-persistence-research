# Joint structural and chronological cover

This cover gives necessary conditions on a partition extracted from **every candidate**. It tracks original density, both degree moments, ordinary missing area, exceptional originals, overlap of witnesses and a score bound. Its coordinates differ from those of the [arbitrary-partition cover](../JOINT_BUDGETS.md). Counts in different covers cannot be compared as volumes. **Global exclusion is open.** Section 5 exhibits a real graph in the new residual set.

## 1. Partition and domain

Use unordered edge mass, total vertex mass one. Write $h$ for original mass, $\delta=1/4-h$, $Q$ for the mean squared normalized degree, $V=Q-4h^2$, and $\sigma=h-Q$ for unordered one-edge triple mass. The moment $Q$ is distinct from the lifetime score $q$. We test $q\ge B_*$ with the [certified benchmark](../BIPARTITE_RESULTS.md). By the [low-density exclusion](../second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md#3-prefix-density-barriers-independent-of-local-rigidity) and [linear comparison](LINEAR.md) it suffices to cover
$$
 .1945\le h\le .249935,\qquad 0\le\sigma\le h-4h^2<.045 .
$$
All extractions can be made in finite approximants and scalar parameters passed to subsequential limits. Use the closed inequalities below at limits, including the [cut certificate](../e5-cut/README.md), whose contradictions are strict on closed outer boxes. The objective passes by [marked sampling](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).

Take a maximum cut with masses $a\le b$ and internal original mass $I$. Then $ab\ge h-I$ and $I\le\min(\delta,\sigma)$ by the maximum-degree neighborhood and average neighborhood cuts. Fix $k=.16$. Remove vertices one at a time whenever they miss more than a $k$ fraction of the **current** opposite side. Stop when neither side has such a vertex. If a side empties put everyone in the removed population $E$ of mass $e$. Sort the surviving sides $X,Y$ by masses $x\le y$. Write
$$
 m=1-e=x+y,\quad s=y-x,\quad z=xy=(m^2-s^2)/4.
$$
Each side is independent since two retained vertices on the same side share an original neighbor. Let $D$ count remaining original holes, $c=z-D$ the retained originals, $P=h-c$ the originals touching $E$, $r$ the originals inside $E$, $u=P-r$. For empty core use $x=y=c=D=0$. We have
$$
 y\le b,\quad s\le 2b-1+e,\quad D\le kz,\quad
 D+k(ab-z)\le ab-h+I,\quad D\le kz+(1-k)/4-h+I.                      \tag{1}
$$
Each discarded opposite pair is counted once at the first removal of an endpoint. The bound on $s$ allows the surviving sides to exchange order.

For $v\in E$ write $p_v,q_v$ for its original degrees to $X,Y$. Both are at most $M=(1-k)b$. This follows at removal for contacts across the cut. For contacts within the original side, the internal and cross degrees $j,l$ obey $j\le l$ by the flip test and $jl\le ab-h+I$ by the missing neighborhood rectangle. Thus $j\le\sqrt{2\delta}\le\sqrt{.111}<.42\le M$. If both contacts are positive, the forced missing rectangle gives
$$
 p_v\le kx,\qquad q_v\le ky,\qquad p_vq_v\le D.
$$
Hence $p_v+q_v\le M$ always, and it is at most $km$ on mixed roots. By Mantel and covariance with $1_E$,
$$
 0\le r\le\min(P,e^2/4),\qquad u\le Me,\qquad
 (P+r-2he)^2\le e(1-e)V.                                             \tag{2}
$$

**Focus.** On $.24007\le h\le .24013$ and $.007576368\le\sigma\le .007636368$ use $I\le.000967824$, $a\ge.4541$ by the cut certificate. Equation (1) gives
$$
 z\ge h-I-(1-k)(\delta+I)/k>.42^2,\quad
 e<.16,\quad s<.26,\quad D\le.010897824,\quad D/z<.065.
$$
Every focused core therefore lies within the chronological table below. This is an interval of actual $\sigma$, narrower than the one-sided hypothesis in some E5 results.

## 2. Coupled witnesses and triples

Let $m_{ij}$ count common neighbors in $E$ of $i\in X,j\in Y$ in whole-population units. Define
$$
 w=\int_E p_v q_v=\int_{X\times Y}m_{ij},\qquad
 \kappa=\frac{\int m_{ij}^2}{e^2 D}\in[0,1],
$$
setting $\kappa=0$ at zero denominator on finite inputs. When taking limits retain the subsequential value even if the limiting denominator vanishes. The [XOR and witness arguments](../JOINT_BUDGETS.md#4-coupling-three-structural-budgets-without-a-cut-assumption) give
$$
 \kappa eD\le w\le\sqrt\kappa\,eD,\quad w\ge xu-ez,\quad
 xu-ec-\sigma\le 2w\le yu-ec+\sigma .                                \tag{3}
$$
Indeed $m_{ij}$ is supported on the holes. Use Cauchy–Schwarz there and $m_{ij}^2\le e m_{ij}$. Expanding $(x-p_v)(y-q_v)$ gives the other lower bound. The exclusive-or prediction of $ij$ from $iv,jv$ errs precisely on one-edge triples. Its positive predictions have mass between $xu-2w$ and $yu-2w$.

The same variables satisfy
$$
 \begin{gathered}
 M u-e M^2\le w\le \min(e k^2 z,(e-r/e)D),\qquad
 4\kappa e^2D\le u^2,\\
 u\le eM-(M-km)\sqrt{\kappa}\,e,\qquad
 r\le e^2\sqrt{\kappa}(1-\sqrt{\kappa})\quad(\sqrt{\kappa}\ge1/2),\\
 t(2h-e-km)_+^2\le(1-t)V,\qquad t=\sqrt{\kappa}\,e .                 \tag{4}
 \end{gathered}
$$
At $e=0$ take $r/e=0$. Expand $(M-p_v)(M-q_v)$. Adjacent exceptional vertices have disjoint witness rectangles. Summing the deficits $D-p_vq_v$ at the two ends of each such edge gives at least $rD$ and at most $e(eD-w)$. The numerator of $\kappa$ is the double integral of intersection areas of witness rectangles. Each intersection for $v,v'$ has area at most $p_v q_{v'}$. Hence the integral is at most $(\int p_v)(\int q_v)\le u^2/4$.

Some common-neighbor set has mass at least $t$ since the second moment is supported on area at most $D$. It is independent in $E$ and consists of mixed vertices. This proves the strengthened incidence bound and the variance test by covariance on mass $t$ with degrees at most $km+e$. An independent set of mass $l\ge e/2$ leaves at most $l(e-l)$ edges in $E$. Indeed each edge in the remainder misses at least $l$ incidences into the independent set across its endpoints. The number of such edges times $l$ is at most $e-l$ times the missing cross mass. Thus the latter covers all internal edges. Use monotonicity on $[e/2,e]$. Essential suprema suffice in the atomless version. No inequality here supplies fresh missing area for a second witness.

**Triple decomposition.** Count one-edge triples entirely within the core by $\sigma_C$ and those with exactly one exceptional vertex by $\sigma_1$. Then
$$
 \begin{aligned}
 (1-k)mD&\le\sigma_C\le mcD/z,\\
 \max(0,ec-(M+s)u+2w)&\le\sigma_1\le ec+su+2eD,\\
 0&\le\sigma-\sigma_C-\sigma_1\le e^2m/2+e^3/6.                   \tag{5}
 \end{aligned}
$$
The upper on $\sigma_C$ is zero at $z=0$. Sum the two core degrees over each hole for the lower bound. For the upper use $\sigma_C=mc-\int_{\rm core} f_C^2$ and Jensen on each side. For one root $v$ with degrees $p,q'$ write $L=\int_{N_X(v)}d_X+\int_{N_Y(v)}d_Y$ with $d_X,d_Y$ the missing core degrees. Its contribution per root mass is
$$
 c+(x-y)(p-q')-p^2-(q')^2+2L-2pq'.
$$
Indeed within-side pairs contribute $p(x-p)+q'(y-q')$. Cross originals incident with neither neighborhood contribute $c-yp-xq'+L$ because no original can touch both. Missing crosses incident with exactly one neighborhood contribute $L-2pq'$. The common $p$ by $q'$ rectangle is missing, so $2pq'\le L\le D+pq'$. Thus $2pq'\le 2L-2pq'\le2D$. Use $p^2+(q')^2\le M(p+q')$ and integrate. The last line counts the remaining disjoint triple types.

## 3. Charging exceptional contacts

This part only requires independent core sides. It does not require the maximum cut or the removal rule. Suppose $z>0$ and put $d=D/z$. Let $U$ bound the [weighted internal score minus fill debit](../e5-cap/CAP.md) on the normalized core at weights $(x/y,y/x)$. Project the actual order away from $E$. Removing witnesses can only increase surviving credits on retained events, so the core-only contribution $q_0$ satisfies
$$
 q_0\le L_C=(z^2-D^2)/2+z^2 U.
$$
This uses whole-graph units. We claim
$$
 q\le L_C+P/2+c(e-e^2/2-P)-\frac{e c^2}{2y}.                         \tag{6}
$$
Sort all originals touching $E$ first within the prefix. Triangle-freeness preserves total prefix reward and all suffix graphs. In marked laws first extend credits through the prefix if necessary. Originals touching $E$ earn at most $P/2$. Core originals on suffix events touching $E$ have provisional credit $c$ on event mass $e-e^2/2-P$.

For each root $v$ consider **only** its contacts to the core. At cumulative contact mass $l$, the product of the two contacted side masses is at least $y(l-y)_+$ by minimizing at a feasible endpoint for the split of $l$. At least $[y(l-y)-D]_+$ core originals are therefore dead by this root alone. At the end of the prefix this positive part is zero by triangle-freeness. Its integral on remaining contacts is
$$
 \int_{y+D/y}^{x+y} (y(l-y)-D)\,dl=c^2/(2y).
$$
In finite orders the post-event sum dominates the increasing integral. Each contact has one exceptional endpoint. The debit is taken on a disjoint event set for each root. A core original killed by several roots may be absent at many events, but no (original, event) pair is deducted twice. No debit is taken on events inside $E$. Integrating against root mass gives (6), even with correlated neighborhoods. The same $D$ bounds possible overlap at each contact and is never subtracted as a separate loss per root.

**Weighted interpolation.** For $j/200\le d\le(j+1)/200$, $0\le j\le12$, we use $U_1,U_{5/4}$ from the [unit replay](../e5-cap/replay.log) and [second replay](tilt.log) at cap $.16$, computed by the [three-clock grid](../e5-cap/CAP.md). For one path and $R=y/x$ the objective is $A/R+BR-C$ with $A,B\in[0,1/2]$, $C\ge0$. It is convex. Interpolate the endpoint bounds linearly on $[1,5/4]$. Above $5/4$ add $(R-5/4)/2$ to $U_{5/4}$. These bounds increase by the checked ordering of the two tables. Use $R_+=y_+/x_-$ and the largest applicable upper. When $x_-=0$, $z_-=0$ or $d_+>.065$ skip the test. Intervals sharing a single endpoint can use either valid row there.

**Nonbipartite application.** On the entire domain
$$
 .0134\le e\le .01345,\quad 0\le s\le .0001,\quad
 .00519\le D\le .00521,\quad P\le .00194,\quad h\le .24013
$$
with independent core sides and the $.16$ core cap, (6) gives $q\le .0435036357<.04355$. No condition is imposed inside $E$ beyond triangle-freeness of the original graph. This covers the [near-sharp focused five-cycle](../e5-cut/README.md#5-realizations-and-scope). Its retained square has one $t_0\times t_0$ hole with $t_0=.0721116577$, and $P=2et_0$. Peel the exceptional class first, since its opposite degree is $t_0$. The remaining core has $t_0/x<.16$. Thus a prefix close to the obstruction for maximum-cut repair is strictly excluded for persistence.

### A separate test at global attainment

Write $q_j$ for credits involving exactly $j$ exceptional endpoints. At a global maximum,
$$
 \sum j q_j=4e q,\qquad
 L_C\ge q_0=(1-4e)q+\sum_{j=2}^4(j-1)q_j
             \ge (1-4e)q+P^2/2+cr .                                 \tag{7}
$$
Indeed reweight the exceptional population by $1+\epsilon$ and renormalize. Successful disjoint comparisons persist. The resulting lower competitor $\sum(1+\epsilon)^j q_j/(1+e\epsilon)^4$ touches the maximum at zero with both signs allowed. To see this on maximizing finite sequences, pass to limits of the five credit sums. For rational $\epsilon$ use integer clone factors in that ratio for the two populations, expanding each old edge in order into its complete block and appending within-class pairs. Every successful pair of disjoint edges lifts with the product multiplicity, as a witness would project to an old triangle. Repeated labels contribute $O(n^3)$ before expansion. Use rational variations of both signs and differentiate at zero. For the last inequality every unordered pair of originals touching $E$ supplies one prefix credit with at least two exceptional endpoints. So does every pairing of an internal $E$ original and a core original. The classes are disjoint. The test applies to globally maximizing sequences along subsequences of their chosen partitions. It cannot be imposed on every order with $q\ge B_*$.

## 4. Interval implementation

Use axes $(h,\sigma,e,s,D,\kappa)$, with $P=h-z+D$, $Q=h-\sigma$, $V=Q-4h^2$ constrained simultaneously. All intervals are closed with endpoints in [cover.json](cover.json) in units $10^{-10}$. The [verifier](verify.py) uses integer products, outward division and floor or ceiling square roots.

* **V,L.** Reject $V_+=h_- -4h_-^2-\sigma_-<0$ using $h>1/8$. For the [linear band](LINEAR.md) use the distance of the outward square-root interval to $[.06741,.06742]$ and the largest right side in (4) of that note.
* **G,P.** Set $I_+=\min(\sigma_+,1/4-h_-)$ and bound $b$ above by $(1+\sqrt{1-4(h_- -I_+)})/2$, tightened in focus by §1. Enclose $x,y,z$ directly. Impose $y\le b_+$ and $s\le2b_+-1+e_+$. Reject $kz_+<h_- -I_+-(1-k)/4$ or infeasibility in (1). Intersect $c=z-D$ with $[0,h_+]$.
* **E.** Intersect $P=h-c$ with $[0,e_+-e_+^2/2]$. Bound $r$ below by $\max(0,P_- -Me_+)$ and above by $\min(P_+,e_+^2/4)$. Enclose $u=P-r$ and use (2) with the interval distance between $P+r$ and $2he$. Evaluate $M$ at $b_+$.
* **T,W,J.** Use (5) first with $w\ge0$, then with the resulting upper on $2w$. Intersect it with (3) and (4). In $(e-r/e)D$ take $e_+,r_-,D_+$. Check the square of the nonnegative lower for $2w$ against $4\kappa_+e_+^2 D_+^2$. For the independent-set and mixed-root inequalities use the lower endpoint of $\sqrt{\kappa}$ rounded down. A smaller lower bound on the forced independent set weakens the test on $r$ above $1/2$. W uses shared holes or overlap. J uses the mixed population or its variance.
* **C.** Compare (6) with $.0437272942<B_*$. First increase $P,c,e$ independently in the positive expression, replacing a negative contact budget by zero. This is valid since $P/2+c(L-P)_+$ increases in $P$ for $c\le1/2$. Use $e_- c_-^2/(2y_+)$ for the debit.
* **S.** On $4e_+<1$ use (7) to require $L_C-(1-4e)B_*\ge P^2/2+cr$. Substitute $D_-,s_-,P_-,c_-,r_-$, the lower benchmark and the same upper on $U$. Check both endpoints of $e$. Indeed $z^2$ is convex in $e$ for $1-e\ge s_-$, since $z$ is nonnegative convex. If the upper endpoint goes beyond this range, using the nonnegative quadratic square there still bounds the limiting endpoint at $1-e=s_-$ because the remaining linear term increases with $e$. This test only excludes global attainment.

For C there is a second upper when $U\le1/2$, $e_+\le y_+$ and $z_-\ge D_+$. Substitute for $P$ in (6) and replace the debit denominator by $2y_+$, obtaining
$$
 g=h(1/2-c)+(U-1/2)z^2+D^2/2-s^2c/2-ec^2/(2y_+).
$$
It increases in $h,D$ with $c\ge0$, so use their upper endpoints. For fixed $s$ the derivative in $e$ is at least $mh/2-c^2/(2y_+)\ge m(h/2-z/4)>0$ when $m>0$, since $y_+\ge m/2$ and $z\le m^2/4$. At $e=e_+$ it is convex in $s^2$, since after eliminating $s^2$ the quadratic coefficient in $z$ is $U+3/2-e/(2y_+)>0$. Evaluate both endpoints. Here $z_-\ge D_+>0$ guarantees $s\le m$ even at those corners. Round $z$ down with $s$ fixed in the displayed expression, since that expression decreases in $z$.

## 5. Ledger and replay

| Domain | Total | C | S | Unresolved for arbitrary orders | Unresolved for global attainment |
|---|---:|---:|---:|---:|---:|
| [Global](global.codes.gz) | 11,151,360 | 621 | 840 | 472,822 | 471,982 |
| [Focus](focus.codes.gz) | 4,685,824 | 6,526 | 70,996 | 216,031 | 145,035 |

Codes give first rejections. For arbitrary orders count S and ? as unresolved. Each decompressed byte is indexed in lexicographic zero-based order with $\kappa$ fastest. The manifest includes counts by density and defect, upper tables and SHA-256 digests. A score comparison does not preclude graph realization. Separate cut-entry and profile tests are not imposed using unrecorded coordinates.

**Reproducible residual.** Use the [two disjoint patches](../e5-profile/README.md#6-a-remaining-example-at-the-same-moments) at $h=.2401,\sigma=.007606368$. The balanced cut has no internal originals. Peel both affected row populations. Each misses more than $.16$ of the opposite side and the remaining core is complete. With $k'=.000847592/.0049$ the parameters are $e=s=.02+.0049/k'$, $D=\kappa=0$. Focused indices $(0,0,38,19,0,0)$ give byte 1397792, a question mark. Global indices $(10,7,2,2,0,0)$ give byte 9732352, also a question mark. This can be realized with rational finite blow-ups using cyclic shifts in the second patch. It verifies graph feasibility without asserting a competitive order. For comparison the near-sharp five-cycle maps to focused byte 366247 with code C and global byte 9732119 with code ?. Its neighborhood proof in §3 does not depend on the mesh.

[Example checks](check_cases.py) additionally scan all labeled triangle-free graphs through order six in the density range and all 376,896 single-root insertion histories for four small rectangle sizes. These tests do not replace any inequality. [Recorded output](replay.log)

From the parent directory run the [full replay](../replay_e5_e6.sh) with Bash for all computations including compilation with undefined-behavior checks. For these ledgers alone, with recorded weighted inputs, run the following here. No Lean verification is claimed.

~~~sh
python3 -BS verify.py
python3 -BS check_cases.py
~~~
