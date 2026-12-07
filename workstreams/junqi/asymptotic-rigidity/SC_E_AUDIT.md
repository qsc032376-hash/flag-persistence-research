# Maximum cuts, the two nine-vertex witnesses, and their blow-ups

The numerical violations reported for the two named graphs are correct. The second graph is unicyclic. Under uniform independent cloning their SC-E violations eventually disappear. Under nonuniform cloning either graph gives connected examples arbitrarily close to the bipartite benchmark for which even the **unpenalized** comparison with the biclique on the unique maximum cut fails. The choice of cut matters at leading order.

Let $Q^*(H)$ maximize the sum of lifetimes of the designated triangle-free prefix edges, allowing arbitrary suffixes. Write $F_n(p)=Q^*(K_{p,n-p})$, $B_n=\max_p F_n(p)$, and $F,B_*,\alpha_*$ for the normalized restricted limit, its maximum and its maximizing smaller-side fraction. For a cut with $D$ missing cross pairs and $I$ internal edges put $E=D-I$. Youyang's finite SC-E asks for **some maximum cut** with $Q^*(H)\le F_n(p)-E(E+1)/2$. The near-optimal finite version assumes $Q^*(H)\ge 2B_n/3$. The asymptotic hypothesis P4 in the report uses $Q^*(H)\ge (B_*-\eta_0)n^4$ for some fixed $\eta_0>0$ and permits an additive uniform $o(n^4)$.

## 1. Audit and independent finite certificates

The supplied report is byte-identical to `workstreams/youyang/RESULTS.md` in bundle commit `cb320460725b051fdab51844f596c67a1a964e42`. The report SHA-256 is `354d87c0468cbcdcc9d2d58882e92b57ca0f927f9a4ac02f360628f884cf4f59`; the bundle SHA-256 is `09d6beb1c50a8f5a1279a62d14afacf0d512faf6dd7a3d47fbb27ca4c22cd43e`. The bundled score table has SHA-256 `5ae0b515b503ed2f312ff7be1bfd710b5498e8eb93fdf79f7f84aa1729631457`. Counting maximum cuts independently on its 1,380 connected rows reproduces the two exceptions, conditional on the table's score column. We independently optimized the full suffix for **both exceptions**.

| graph6 | Neighbors of 7 | Neighbors of 8 | $h$ | $D$ | $Q^*$ | SC-E ceiling | Fraction of $B_9$ |
|---|---|---|---:|---:|---:|---:|---:|
| `H???FaM` | 0,1,2,3 | 0,4,5,6 | 8 | 6 | 155 | 154 | $155/254$ |
| `H???FbM` | 0,1,2,3 | 0,1,4,5,6 | 9 | 5 | 161 | 160 | $161/254$ |

These lists specify every edge. Both graphs are connected and bipartite, so the unique maximum cut up to exchange is the color cut and $I=0$. Every large-side vertex has a neighbor; no two columns are missing on both rows. In the second graph $7,0,8,1,7$ is a four-cycle, and connectedness with nine edges gives cycle rank one. The four smaller-side split scores at nine vertices are $92,175,232,254$. For a fixed interleaving of internal edges, clique growth on each side simultaneously minimizes the number of vertices incident to an internal edge and hence maximizes the live rectangle. After the first edge of a growth block the remaining edges of that block do not activate any vertex; moving them immediately after the first weakly raises their rewards without damaging other slots. The two-sequence block DP in the verifier consequently computes the exact split scores.

**Reverse exact solver.** Let $M$ be the set of missing pairs. Starting with $A=M$, protect originals in reverse order of their death. Inside $A$, to protect $uv$ remove the missing witness edge whenever a triangle through $uv$ has its other witness edge in $H$. For each remaining third vertex with two witness edges in $A$, remove either one. These two-edge choices are disjoint as the third vertex varies. This enumerates exactly the inclusion-maximal subsets $S\subseteq A$ in which $uv$ survives. Previous protections persist by deletion.

With $U$ the unprocessed originals, take the maximum of $|S|+V(U\setminus\{e\},S)$ over $e\in U$ and these maximal subsets for $e$. The empty continuation has value zero. To prove exactness, any real order gives nested sets of suffix events strictly preceding each original death, allowing ties. Their size sum is the suffix reward. In reverse order each such set can be enlarged to a maximal feasible one inside the preceding enlarged set, so the recurrence dominates this sum. Conversely insert the differences of a maximizing chain from smallest set to largest, then append the remaining events. Every protected edge survives through its entire assigned set, attaining at least the size sum. Adding $h(h+1)/2$ gives the exact score. The implementation memoizes states and may skip a branch with $|U|\,|S|$ at most the current best. All remaining sets have at most $|S|$ members. Direct triangle enumeration replays each reconstructed order. [Solver](verify_sc_e.py) · [Edge orders and live counts](sc_e_finite.json)

## 2. The two-thirds version already fails on 19 vertices

Take a biclique with parts $X\cup C$ and $B\cup Y$, of sizes $(|X|,|B|,|C|,|Y|)=(3,12,1,3)$, and remove $X\times Y$. The resulting connected bipartite prefix has 51 edges. Grow the clique on $Y$, insert $B\times Y$ one $B$ vertex at a time, then grow the clique on $B$. Finish arbitrarily. The successive contributions are $1326,145,1494,660$, totaling **3625**. For the first internal run the 48 originals to $B$ always survive and the lone $C$ vertex still sees each unactivated vertex of $Y$. In row $i$ of the second run all 36 edges $X\times B$ and $12-i$ edges $C\times B$ survive. The final run contributes $3\binom{12}{3}$. All originals are dead at its end.

The exact split DP gives $F_{19}(4)=3654$ and $B_{19}=5292$. Hence $Q^*\ge3625>2B_{19}/3=3528$, but the unique maximum cut gives ceiling $3654-\binom{10}{2}=3609$. This is a constructive refutation; the exact unrestricted suffix optimum of this prefix is unnecessary. It also refutes the finite near-optimal bipartite version C2 in the supplied report.

## 3. A near-benchmark obstruction to maximum-cut rigidity

**Theorem.** For every $\eta>0$ there are blow-ups of either nine-vertex graph with a fixed vector of positive integer clone multiplicities followed by a common scaling $r\to\infty$ such that
$$
 \liminf Q^*/n^4>B_*-\eta,\qquad
 \liminf (Q^*-F_n(p_n))/n^4>0 ,
$$
where $p_n$ is the smaller side size of the unique maximum cut. Thus no uniform $o(n^4)$ error saves the maximum-cut hypothesis P4, even with its defect penalty removed. The obstruction concerns the selection of the comparison biclique. The unrestricted leading coefficient remains open.

**Construction.** Merge vertices with identical neighborhoods. Both examples reduce to the path $L-U-C-V-R$; $L,R$ are private leaves of centers $U,V$, and $C$ consists of their common neighbors. Complete blow-ups of all five classes with positive sizes occur as nonuniform blow-ups of either original, by dividing each class's mass among its original vertices. The unique maximum cut is $L\cup C\cup R$ against $U\cup V$.

Put $p=\alpha_*$, $q=1-p$. First ignore the two connector classes $C,V$. Give $L,U,R$ masses $p,q-e,e$ with $e>0$ small. The only original edges on this core are $L\times U$. Compare with the **alternative** biclique $L$ against $U\cup R$. Fill all missing $L\times R$ pairs first, then replay an asymptotically optimal biclique order for this alternative split. Its initial larger-side clique can take the vertices of $R$ first. Indeed the first pooled larger-side block has strictly higher score than the smaller-side one at $p<q$ and grows to limiting size $3q/4$. The restricted Betti schedule attains the same leading $Q$ by the pointwise $O(n)$ clique-count comparison. Choose $e<3q/4$. The prefix plus fill loss is exactly $D'(D'+1)/2$ with $D'=|L||R|$. A later slot loses at most $D'$ original edges compared to the full biclique. After the first $\binom{|R|}{2}$ internal insertions every $R$ vertex has an internal neighbor, so no later slot loses any. The core's normalized achievable value is therefore at least
$$
 B_*-p^2e^2/2-pe^3/2 .                                       \tag{1}
$$
This estimate uses an explicit continuation. [Restricted scheduling proof](../BIPARTITE_OPTIMUM.md) · [Clique-count comparison](ASYMPTOTIC_RIGIDITY.md)

Now give $C,V$ mass $t=e^4$ each and scale the three core masses by $1-2t$. Put all originals first, replay the above core suffix, then append all other edges. During the replay both incident edges of any connector witness for a core original would already have been in the triangle-free prefix. Hence all credited core incidences persist. The score is at least $(1-2t)^4$ times (1) at leading order. The smaller-side fraction of the forced cut is $p'=(1-2t)(p+e)+t=p+e+O(e^4)$, and its unordered missing mass is $e(q-e)+O(e^4)$ by the cut product minus the original edge density. Since $F(p')\le B_*$, subtracting the SC-E target from our construction gives at least
$$
 \tfrac12(q^2-p^2)e^2+O(e^3)>0
$$
for sufficiently small fixed $e$. Fixing $e$ first is essential: this supplies a positive limiting excess for sequences in any prescribed benchmark neighborhood.

**Even the comparison without the penalty fails.** In the [restricted split proof, §5](../BIPARTITE_OPTIMUM.md) write $s=p/(1-p)$. Its derivative numerator $D$ satisfies $D(s)=0$, $D(1)=-27/128$, and $D(v)/v^2$ is convex. Taking the tangent at $s$ and the secant to 1 gives
$$
 -F''(p)=-D'(s)/(1+s)\ge\frac{27s^2}{128(1-s)(1+s)}>p^2.
$$
The last inequality is equivalent to $s>101/155$ and holds since the certificate gives $s>0.76$. The derivative identity follows by differentiating $F(v/(1+v))$ at its critical point. Taylor expansion at $p$ gives $F(p')=B_*+F''(p)e^2/2+o(e^2)$. Subtracting this from (1) with the scaling factor gives a strictly positive difference for all sufficiently small $e$. Choose $e$ small enough for the desired $\eta$. Rational approximations of the five masses preserve both strict inequalities: the same construction at a nearby core split $p_0$ has $F(p_0)$ in place of $B_*$ and continuous error terms. Clear denominators, distributing the masses positively among vertices in each twin class. This realizes the claimed fixed multiplicities. Uniform convergence of the finite restricted split scores gives the theorem. ∎

As $e\downarrow0$, both the constructed lower bound and the actual optimized value approach $B_*$ in iterated limits. For the upper assertion apply the near-biclique cut estimate to the forced cut with $O(e)$ missing mass. These examples are within $O(e)n^2$ edits of a biclique. Thus they do not refute qualitative edit stability. They rule out the specific sufficient hypothesis in P4; its conditional implication is unaffected. A structural argument allowing a different cut or proving rigidity directly still has to handle arbitrary deterministic prefix supports.

**Normal orders and all fields.** The lower construction can have $H$ as its actual free-edge prefix and every suffix insertion close a triangle. Choose $v_0\in V$, $u_0\in U$, and $c_0\in C$. Insert $v_0u_0$ using witness $c_0$, then $v_0 l$ for each $l\in L$ using $u_0$. Now every fill $l r'$ with $r'\in R$ uses $v_0$. Every subsequent internal core insertion closes a triangle in the completed alternative biclique. During this entire replay $u_0$ is the only $U$ neighbor of $v_0$. Thus the only additional original core edges that can die via this connector are in $L\times\{u_0\}$, costing at most $|L|\binom n2=O(n^3)$ incidences. Other connectors have only original incident edges during the replay. Finally, any connected noncomplete graph has two nonadjacent vertices at distance two: use a shortest path between nonadjacent vertices. Repeatedly adding such edges completes the graph legally. All preceding originals were free because $H$ is triangle-free. The schedule-wise bound $P(\pi)\ge Q_H(\pi)-(n-1)\binom n2$ carries the same leading-order lower construction to degree-one total persistence over every field. The restricted biclique Betti and lifetime maxima have the same leading $F$. Thus restricting a fixed-cut comparison to normal orders or passing to homology does not restore it. [Rank comparison](../TRANSFER.md)

**Cuts within a vanishing edge fraction of maximum.** The same obstruction applies to cuts losing $o(n^2)$ crossing edges on each fixed positive-mass example. To see this, let $x_i$ be the fraction of a class flipped relative to the proper coloring. The lost crossing mass on a path edge $ij$ is $w_iw_j[x_i(1-x_j)+(1-x_i)x_j]$. Along any convergent subsequence with total loss tending to zero, each adjacent pair must have equal flip fractions in $\{0,1\}$. Connectivity makes every limit cut the proper coloring up to exchange. Its split thus has the same limiting $F$. Flipping the entire class $R$ instead switches its side at a crossing cost of $t(1-2t)e$; this can be very small, but is positive at fixed $e$.

The nearest biclique makes the opposite choice for $R$. An edit-minimizing cut can take whole classes: with all other splits fixed, the edit cost is affine in the split fraction of one class apart from its within-class crossing cost $w_i^2 x_i(1-x_i)$, which is strictly concave. Thus a minimum is at an endpoint. The classes $L,U$ must be separated for small $e$, since placing them together costs their positive limiting edge mass and a cut of cost $O(e)$ exists. Conditional on that separation, placing $R$ with $L$ costs $|R||U|$ in their missing cross pairs, whereas placing it with $U$ costs $|R||L|$. Changes involving the two connector classes cost $O(t)$ in all. Since $q>p$, the nearest cut places $R$ with $U$ and has normalized cost $pe+O(t)$ (using limiting masses). This explains why the counterexample to maximum-cut selection is consistent with edit stability.

## 4. Uniform blow-ups obey a different inequality

Let every original vertex be replaced by $r$ independent clones, each original edge by the complete block of clone edges. The five classes in the order $(U,V,C,L,R)$ then have sizes $rw_i$, with $w=(1,1,1,3,3)$ or $(1,1,2,2,3)$. Below all edge masses are divided by $r^2$, so the total possible edge mass is at most $81/2$. Write $h=8$ or 9 for original mass.

**State bound for blow-ups of a triangle-free template.** At a given suffix state sample one uniform representative independently in each class. Record the graph $G$ on the classes with sampled cross edges and with a loop at a class if its representative has a neighbor within that class. It contains the original template $T$. Let $Y(G)$ be the weight of original blocks $ab$ for which there is no class $z$ with both $az,bz\in G$, using weight $w_aw_b$. The actual live original mass $\ell$ is at most $\mathbb E Y$. A distinct third class gives an actual sampled witness. A loop at an endpoint of an original gives a witness because that endpoint's whole class shares the opposite original neighborhood. Thus even an unsampled internal neighbor certifies death.

Condition on the loop statuses $\xi$ of classes in $S=\{C,L,R\}$. If $t_i$ is their activated fraction, these bits are independent Bernoulli variables with parameters $t_i$. Let $X(G)$ count twice the sampled cross-insertion mass, weighting each present nonoriginal cross pair $ij$ by $2w_iw_j$, plus $w_i^2$ per sampled loop of a class outside $S$. The true inserted mass $u$ satisfies
$$
 2u\le\mathbb E X+\sum_{i\in S}w_i^2t_i^2 .
$$
This follows by unbiased cross-pair sampling. Internal edges are confined to the activated vertices, so their doubled mass is at most $w_i^2t_i^2$, and for unconditioned classes also at most $w_i^2t_i$. For any nonnegative rational price $a/b$ put $K_\xi=\max_{G\mid\xi}(bY(G)+aX(G))$. Consequently
$$
 b\ell+2au\le\sum_\xi K_\xi\prod_{i\in S}t_i^{\xi_i}(1-t_i)^{1-\xi_i}
                    +a\sum_{i\in S}w_i^2t_i^2 .                \tag{2}
$$
The maxima require only $2^{11}$ looped supergraphs in these cases. This estimate applies with arbitrary class weights, a chosen subset of loop statuses, and any triangle-free template. Successive states need not be independently realizable for an integrated upper bound.

**Rational integration.** The right side of (2) is separately convex in each $t_i$, so each price's maximum on a box is attained at a corner. The verifier partitions each axis into 36 equal intervals. At the corners it divides by $b$ and rounds the intercept upwards to units of $1/2000$. At $u=j/24$ it subtracts $2u a/b$ rounded down to the same units. For each box it takes the minimum of these valid upper bounds, and then the maximum across boxes. All values are computed with bounded integers; the exact price lists and results are saved. The resulting step function uses left endpoints, is nonincreasing in $u$, and is nonnegative up to $u=81/2-h$: the all-activated corner and all-complete sampled state give a nonnegative bound for every price there. The integral from 0 to $81/2-h$ dominates the discrete right sum of true post-insertion live masses; the final finite time is no greater than this endpoint. Adding $h^2/2$ gives the table below. The exact finite prefix requires an additional $h/(2r^2)$ after normalization by $r^4$.

| Prefix | Certified upper on $Q^*/r^4-h/(2r^2)$ | Leading lower on the SC-E ceiling divided by $r^4$ | SC-E proved for every |
|---|---:|---:|---:|
| `H???FaM` | $1509287/8000$ | $583/3$ | $r\ge9$ |
| `H???FbM` | $9551899/48000$ | $1199/6$ | $r\ge59$ |

Indeed the unique maximum cut gives $K_{2r,7r}$. Growing the $7r$-side clique first earns at least $\binom{14r^2+1}2+2r\binom{7r}3$. Subtract $\binom{dr^2+1}2$ for $d=14-h$. Divided by $r^4$, the result is
$$
 T-49/r+(7+14/3-d/2)/r^2,\qquad T=98+343/3-d^2/2 .
$$
The last numerator exceeds $h/2$. The margins between $T$ and the certified upper constants exceed $49/r$ in the stated ranges. This proves disappearance under uniform scaling without extrapolating scores from finite runs. The checks here do not decide factors $2$ through $8$ for the tree or $2$ through $58$ for the unicyclic graph. [Integer verifier](verify_sc_e_blowups.py) · [Price and integral certificates](sc_e_blowups.json)

## Reproduction

From this directory run

```sh
python3 verify_sc_e.py --check
python3 verify_sc_e_blowups.py --check
```

The first requires only the standard library. The second uses NumPy for integer array operations. To compare the *supplied* nine-vertex score table's exceptions, optionally pass its extracted file to `verify_sc_e.py --score-table PATH`. The finite solver, replay, blow-up upper bounds, and construction proofs do not use that table.
