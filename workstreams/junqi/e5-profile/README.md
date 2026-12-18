# A lifetime gap for the two positive-defect projections

**Computer-assisted theorem.** Let the original graph or kernel be bipartite with parts $A,B$ of mass $a=b=1/2$. Use whole-population units throughout. Assume $.24007\le h\le .24013$ for the unordered edge mass and that every $B$ vertex has original degree at least $.48$ (almost everywhere for kernels). For each empty original rectangle $U\times V\subset A\times B$ write $u=|U|$, $w=|V|$. Empty means zero edge mass. Either of these two hypotheses suffices.

| Hypothesis on every empty rectangle | Upper bound on limiting designated lifetime |
|---|---:|
| $uw\le .002$ | $1397520861065/32000000000000$ |
| $u\le .0085$ or $w\le .04$ | $1397480095513/32000000000000$ |

Both bounds are below $.043673<B_*$ by the [benchmark certificate](../BIPARTITE_RESULTS.md). All orders completing the prefix are allowed. For a finite graph add $2/n$ to the displayed upper bound for $Q^*(H)/n^4$. The proof uses no constraint on $\sigma$. It resolves the two particular real prefixes in [Joint budgets §3](../JOINT_BUDGETS.md) and classes around them. The focused projection without a split or rectangle constraint remains open.

Section 5 allows **nonbipartite** triangle-free prefixes under the same cross conditions and an additional internal degree bound. It gives a common upper below $.043685$.

For the 500-vertex cyclic example the smallest column degree is $240/500$. At $1,\ldots,10$ rows the maximum numbers of columns of an empty rectangle are respectively $161,113,102,88,83,70,66,44,41,27$. Larger row sets have no common empty column. Thus the largest area is $462/500^2=.001848$. For the fractional example the column degree is $2401/5000$ and any empty rectangle of positive width can use only the $99/12203$ mass of inactive rows. Both have $h=.2401$ and $\sigma=.007606368$. [Exact checks](verify_witnesses.py)

## 1. Chronological accounting

Use the [marked graphon model](../global-structural-theory/ORDERED_GRAPHON_THEORY.md) with time rescaled so all insertions have total mass $1/2$. A suffix state has present graph $G$, live original mass $\ell$, and still missing cross mass $M$. Every live cross has no common present neighbor. For conditional kernels, the probability of a live mark times the two present probabilities at a possible witness vanishes almost everywhere. This follows by conditional independence and the sampled triangle condition. Thus the support of a vertex's live opposite neighborhood times the support of its present internal neighborhood is an empty rectangle of the current graph, up to null sets. Its two side masses dominate the corresponding integrated degrees. All counts below use this observation or integrate the same zero-product relation. They also work if earlier deaths are credited conservatively.

Write $x,y$ for the square roots of twice the respective internal insertion masses on $A,B$. These radii increase from zero to $a,b$. The internal clock is $ds=x\,dx+y\,dy$. A column is active if its present internal degree is positive. Each active column has live mass at most $m=.02$ since all its live rows must miss an internal neighbor of the column, whose original missing degree is at most $m$. Hence it has lost at least $.48-.02=.46$ of the originals incident to it. There are at least $y$ units of active columns by edge capacity.

A fill is the insertion of a missing cross. The prefix and fills at reward $h$ together would give
$$
 h^2/2+h(ab-h)=((ab)^2-(ab-h)^2)/2 .
$$
At each actual fill $f$ subtract the debit $h-\ell_f\ge .46 y_f$. Define $\lambda(y)=11y/5$. Charge every still missing cross at this rate during internal events. Its total charge before its fill is at most
$$
 \frac{11}{5}\left(y_f\frac{x_f^2}{2}+\frac{y_f^3}{3}\right)
 \le\frac{11}{5}\left(\frac18+\frac1{12}\right)y_f<.46 y_f
$$
when $y_f>0$, and zero otherwise. Tonelli's theorem now gives the score bound
$$
 q\le \frac{(ab)^2-(ab-h)^2}{2}+\int(\ell-\lambda(y)M)\,ds .       \tag{1}
$$
The integral still follows a single monotone path. We will keep the charge on the inactive columns separate from that on the active columns.

## 2. Active columns

Let $J$ denote the inactive columns, of mass $\nu$, and let $P=b-\nu$ be the active mass. Put $M_0$ for the missing cross mass on $J$ and $M_1=M-M_0$. For any row let $p$ and $z$ be its live mass and current missing mass on active columns. Thus $p+z\le P$. Every ordered choice of a live and a present active column in that row must lack an internal edge. Integrating in the row, each missing internal pair gets weight at most $m$, the maximum live mass of its first column. Thus
$$
 \int_A p(P-z)\le m(P^2-y^2).
$$
For $0<C\le1$, $P>0$ one has
$$
 p-Cz\le\frac{(1+C)^2}{4C}\frac{p(P-z)}{P}.
$$
For fixed $z$ it suffices to check the endpoints $p=0,P-z$ by affinity. At the second endpoint the difference of right and left sides is $((1+C)(P-z)-2CP)^2/(4CP)$. Integration proves
$$
 \ell_1\le\min\left(mP,\ \frac{m(1+C)^2}{2C}(P-y)+C M_1\right) .       \tag{2}
$$
Here $\ell_1$ counts live originals on the active columns. The case $P=0$ is immediate. This argument works on any opposite subset of rows, using its own missing mass and any valid cap on the active columns' live degrees into that subset.

## 3. Inactive columns and common rectangles

Let $Z$ be the supremum of the areas of still empty rectangles in $A\times J$, so $Z\le M_0$. Fix an upper bound $\rho\ge Z$. We give a bound $W$ on the live mass $\ell_0$ on $J$ using a lower bound $i\le x$ and an upper bound $V\ge\nu$. Use the same mass units for $a,m,i,V$, and their squares for $\rho$ and live mass. This homogeneity allows integer units in the implementation.

Let $r$ be the mass of rows having zero live degree into $J$. On each other row let $d$ be its current internal degree and $l>0$ its live degree into $J$. Its internal neighbors and live columns give the rectangle constraints
$$
 0\le d\le m,\qquad l\le V,\qquad dl\le\rho .
$$
In particular $d\le m$ uses the original missing-degree cap on any of its live columns. The area cap applies to the same two neighborhoods. Counting all internal pairs touching a live row by degrees, we get
$$
 i^2\le r^2+2\int_{l>0} d.
$$
Whenever $l\le V-\phi(d)$ for a nondecreasing convex function $\phi$ vanishing at zero, Jensen gives
$$
 \ell_0\le(a-r)(V-\phi(D_r)),\qquad
 D_r=\frac{(i^2-r^2)_+}{2(a-r)}\le m .                           \tag{3}
$$
At $r=a$ use zero. The two choices below cut down the live mass when the same empty rectangle would otherwise have to support too many internal and live neighbors.

* For any area cap use $\phi(d)=(Vd-\rho)_+/m$. Indeed $V-l\ge(Vd-\rho)_+/d$ for $d>0$.
* Under the second hypothesis also use $\phi(d)=(V-k)_+(d-t)_+/(m-t)$ where $t=.0085$, $k=.04$. If $d>t$ then $l\le k$. Take the minimum of the two resulting upper bounds.

Here are explicit maximization rules for (3). For $0\le d\le m$ write
$$
 R_d=\begin{cases}
 0,&i^2\le2ad,\\
 d+\sqrt{i^2-2ad+d^2},&i^2>2ad.
 \end{cases}
$$
This is the least feasible $r$ for $D_r\le d$ by the quadratic inequality. Each $\phi$ is zero up to a threshold $d_0$ and then affine with nonnegative slope. Use $d_0=\min(m,\rho/V)$ for the first bound when $V>0$, and $d_0=t$ for the second. At $V=0$ set $W=0$. The following maximum bounds (3).
$$
 W=\max\left\{
 (a-R_{d_0})V,\quad
 (a-R_m)(V-\phi(m)),\quad
 a(V-\phi(i^2/(2a)))\ \text{if } i^2\le 2am
 \right\}.                                                       \tag{4}
$$
Indeed for $D_r\le d_0$ the first term suffices. Where $d_0\le D_r\le m$ and $r\le i$, (3) is a convex quadratic in $r$ on each interval. Its maximum occurs at a boundary $D_r=d_0,m$ or $r=0$, all covered by (4). The endpoint $r=i$ is covered by the first term. This proof allows disconnected feasible intervals.

## 4. Exact calculation and path integration

[The verifier](verify_profile.cpp) uses $R=2000$ units per unit of vertex mass and $R^2$ per unit of pair mass. In this section $S=1000$ is the size of each side, $m=40$, $t=17$, $k=80$, $h_+=960520$ and $D_+=39720$ cap the original mass and original omissions in their respective units. Here $i,j$ are integer lower bounds on the two radii. The desired entry $L_{ij}$ bounds $R^2(\ell-\lambda M)$ in (1) at any radii at least $i/R,j/R$. We use $\lambda_j=11j/(5R)$ as a lower bound on the actual rate.

Cover $R^2 Z$ by closed intervals $[p,\rho]$. In the area case use consecutive endpoints $0,2000,4000,6000,8000$. In the second case use $0,4000,8000,12000,17000$, since $\max(tS,km)=17000$ bounds every area. These covers apply as inserting pairs can only shrink the set of empty rectangles. Compute (4) using the respective upper endpoint. For the first term with $d_0=\rho/V<m$ and $i^2 V>2S\rho$ its upper is
$$
 SV-\rho-\left\lfloor\sqrt{i^2 V^2-2S\rho V+\rho^2}\right\rfloor .
$$
At $d_0=m$ the second term already suffices. For integral thresholds round $R_d$ down, round $\rho/m$ up when used for $V-\phi(m)$, and floor the subtracted cost in the last term. The square root routine checks both neighboring squares in integers.

Put $v=S-j$. The rounded inactive mass $V=\lceil R\nu\rceil$ satisfies $0\le V\le v$. In integer units the active mass is at most $S-V+1$ and its excess over the current radius is at most $v-V+1$. For each $[p,\rho]$ take the minimum of $h_+$ and the following bounds, then subtract $\lfloor\lambda_j p\rfloor$.
$$
 \begin{aligned}
 &\max_{0\le V\le v}( W(i,V)+m(S-V+1)),\\
 &\max_{0\le V\le v}( W(i,V)+c(v-V+1))
      +\lceil D_+(C-\lambda_j)_+\rceil,\qquad
 c=\left\lceil\frac{m(1+C)^2}{2C}\right\rceil .
 \end{aligned}
$$
Use the second line for $C=1/d$ with $d$ in $1,2,3,4,6,8,10,12,16,20,24,32,40,48,64$. These are independent upper bounds from (2). The subtraction spends only $\lambda M_0$, since $M_0\ge Z$. The fee in the second line uses $M_1\le D_+/R^2$ after deducting its own $\lambda M_1$. Running prefix maxima implement the maximization over $V$. Take the largest result over intervals to obtain $L_{ij}$.

Divide each radius path into its $S$ intervals of equal radial width. Sort the $2S$ intervals by their first progress, resolving ties arbitrarily. On starting the block leading to state $(i,j)$, each side has completed at least $(i-1)_+,(j-1)_+$ blocks respectively. This remains true for every internal event of that block regardless of the other side's intervening events. The total internal clock length of block $i$ on the first side is $(2i-1)/(2R^2)$, and analogously for $j$. Hence a longest-path bound on the integral in units $1/(2R^4)$ is given by $P_{00}=0$ and
$$
 P_{ij}=\max\{P_{i-1,j}+(2i-1)L,\ P_{i,j-1}+(2j-1)L\},
 \qquad L=L_{(i-1)_+,(j-1)_+},
$$
omitting unavailable predecessors. Adding $S^4-(S^2-h_+)^2$ to $P_{SS}$ gives the numerators in the theorem by (1). The code uses signed 64-bit integers. Radicands are bounded by $10^{12}+17000^2$, rate numerators by $10^{11}$ and the full path sum by $2S^2 h_+$. The final benchmark cross-products are below $10^{18}$.

For the finite upper, embed each vertex as a cell of mass $1/n$, play the ordered pair blocks consecutively and append the diagonal blocks. Use independent continuous pair marks within each block. Every finite success with four distinct labels survives throughout the corresponding event block, since any earlier witness would project to a finite witness. This kernel has the same original degree and rectangle constraints, since a partially used cell in an empty rectangle may be expanded to the whole cell. At most $2n^3$ finite credits use repeated endpoints. This yields the stated additive error, with no requirement that the finite suffix be legal. The result for the cyclic example concerns the asymptotic score including arbitrary completions of its blow-ups.

## 5. Adding internal originals

Let the original graph now be any triangle-free graph or kernel with a balanced cut. Retain the density range for the **total** original mass, the minimum $B$-to-$A$ degree $.48$ and either empty-rectangle hypothesis. Require maximum original internal degree on $A$ at most $.02$. Then the same denominator $32000000000000$ applies, with numerators $1397912561235$ for the area condition and $1397817652221$ for the second condition. Both are below $.043685$ after division. The finite correction remains $2/n$.

No internal original can lie in $B$ since its endpoints would have a common original neighbor in $A$. Every row with a positive original cross degree automatically satisfies the internal degree condition, since all its internal neighbors must be missing at any original column neighbor. Thus in a finite maximum cut the condition also holds for the other rows, which have no internal originals by the single-vertex move test.

For an explicit nonbipartite example add an edge between the rows with consecutive deletion lengths $161,93$ in the cyclic example. These gaps cover all columns. The two original neighborhoods of sizes $89,157$ are disjoint, so the new edge creates no triangle. One neighbor from each, together with a full row, completes a five-cycle through the new edge. The moments become $h=.240104$ and $\sigma=.007606416$ by adding one edge and increasing the two endpoint degrees by one. The area condition still holds.

Reorder the prefix with all cross originals first. Triangle-freeness preserves the prefix reward and the suffix graphs are unchanged. In the marked limit one may first extend all original credits at least through the prefix, then rerank the two original classes separately by their conditional continuous birth distributions. Write $h_c$ for the cross original mass and $D=ab-h_c$. We have $.24\le h_c\le .24013$ and $D\le .01$. Start the internal clock immediately after the cross originals, including every internal original as an internal step. All the cross-live estimates above hold with $h_c$ replacing $h$.

For each live internal original $ij$ the current missing cross degrees $m_i,m_j$ satisfy $m_i+m_j\ge b$. Summing and using the internal degree bound gives
$$
 b\ell_{\rm int}\le\int_A m_i\deg_{\rm int,live}(i)\,di\le .02M,
 \qquad \ell_{\rm int}\le \eta M,\qquad \eta=1/25 .
$$
This is the [internal-original incidence argument](../second-order-rigidity/INTERNAL_EDGE_COMPARISON.md). Integrating at fills costs at most $\eta D^2/2$ since $M$ decreases from $D$ to zero in the fill clock. At internal events replace the integrand in (1) by $\ell-(\lambda(y)-\eta)M$, with $\ell$ still the cross-live mass.

Consequently the mixed verification uses $D_+=40000$, the nonnegative price $(\lambda_j-\eta)_+$ in place of $\lambda_j$ in §4 and the additional entry cost $\lceil D_+(\eta-\lambda_j)_+\rceil$. These handle either sign of the corrected coefficient. Add $D_+^2/25$ to the final numerator for internal originals credited at fills. The new path sum is at most $2S^2(h_++1600)$ and the same integer ranges suffice.

## 6. A remaining example at the same moments

There are binary bipartite kernels with the same focused moments that fail both rectangle tests. Split $B$ equally into $B_1,B_2$. In $A$ take disjoint sets $A_1,A_2$ of masses $.02$ and $.0049/k$, with $k=.000847592/.0049$. Delete all of $A_1\times B_1$. Delete a biregular fraction $4k$ on $A_2\times B_2$, for example where the difference of the two within-part unit coordinates modulo one is below $4k$. Keep every other cross.

The missing mass is $.0099$ and the two column deficits are $.02,.0196$. Writing $d$ for each vertex's original deficit, the balanced bipartite identity $\sigma=.0099-\int d^2$ gives
$$
 \sigma=.0099-.02(.25)^2-.0049k-.25\big((.02)^2+(.0196)^2\big)=.007606368.
$$
The first empty rectangle has area $.005$. Even allowing internal originals in the proposed cut cannot change the choice of the column side. It excludes both $A_1,A_2$ by the $.48$ degree requirement. If the proposed column side included a positive mass of full old rows, it could contain at most $.02$ mass of old columns, since all neighbors of those rows lie among the old columns. The available old rows have mass below $.48$, a contradiction. This shows the limitation of the two hypotheses and gives no lower bound on lifetime.

## Reproduction

Run in this directory with assertions enabled.

```sh
python3 -BS verify_witnesses.py
c++ -O3 -std=c++17 -Wall -Wextra -pedantic verify_profile.cpp -o /tmp/e5-profile
/tmp/e5-profile
```

The profile computation checks all four numerators exactly. The witness program enumerates every subset of the at most ten missing rows in each column of the finite example, counts the columns containing each subset, and checks the added edge and fractional kernel by rational arithmetic. [Replay](replay.log)
