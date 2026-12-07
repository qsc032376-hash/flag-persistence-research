# Nearest bicliques in a triangle-free graph

Put $K=K_{A,B}$ on the given labeled vertex set, allowing an empty side. Let $R_0=H\triangle K$ be the graph of disagreements. Its edges are the $I$ internal originals and the $D$ missing cross pairs. All finite counts below are unnormalized. We minimize $k=I+D$. A nearest cut may retain internal edges even when $H$ is bipartite.

## 1. Exact simultaneous relocation

**Theorem A1.** A cut minimizes the edit cost globally if and only if every vertex set $S$, $s=|S|$, satisfies
$$
 2e_{R_0}(S,S^c)\le s(n-s).
 \tag{1}
$$
The slack is exactly the change in cost on moving all vertices of $S$ across the cut. With $g_v=n-1-2d_{R_0}(v)$, the equivalent condition is
$$
 \sum_{v\in S}g_v+4e_{R_0}(S)\ge s(s-1).
 \tag{2}
$$
Indeed exactly the $s(n-s)$ boundary pairs toggle their status. Counting the disagreeing boundary pairs by degrees proves (2), and every other cut differs by some such switch. In particular these tests also cover unequal exchanges between the two sides.

Suppose $W$ is a subset of a single side $Z$ of size $z$, the opposite side has size $w$, and $c_v,i_v$ denote cross and internal original degrees. Specializing (1) gives
$$
 e_H(W,Z\setminus W)\le\sum_{v\in W} c_v+\tfrac12|W|(z-w-|W|).
 \tag{3}
$$
Consequently the total internal edges incident to $W$ satisfy the same upper bound with the final quadratic term $-|W|^2/2$ replaced by $-|W|^2/4$. This uses $e_H(W)\le|W|^2/4$ by Mantel. At a singleton, (3) gives $c_v-i_v\ge (w-z+1)/2$. On the smaller side, the mean cross degree of the $s$ lowest-cross-degree vertices is at least $(w-z+s)/2$ for every $s>0$. A set of zero-cross-degree vertices on a larger side can have size at most $z-w$. Both are simultaneous constraints.

Another consequence limits vertices close to a single-vertex tie. In either side let $S=\{v:g_v\le t\}$, $t\ge0$. Every independent subset $J$ of $S$ has size at most $t+1$ by (2). Each neighborhood in $H[S]$ is independent, so $2e_H(S)\le |S|(t+1)$. Applying (2) to $S$ itself gives $|S|\le3(t+1)$. At $t=0$ such vertices form a clique by the two-element test and there are at most two on each side.

**Strict local traps of linear radius.** Let $H$ be the six-vertex path with edges $03,05,12,14,23$ and take $A=\{0,1\}$. The edit cost is 5. Switching $0,3,5$ gives cost 4. The disagreement graph has maximum degree 2. In the uniform blow-up by $r$ clones per vertex, the two costs scale to $5r^2$ and $4r^2$, and the disagreement maximum degree is $2r$. Therefore every nonempty simultaneous switch of size $s<2r$ increases cost by at least $s(6r-s-4r)>0$. Even testing all switches of size less than one third of the vertices can leave a cut a positive normalized distance in objective from the minimum.

If $k=o(n^2)$ and another cut has cost at most $k+u$, the two colorings can be oriented to differ on at most $2(2k+u)/n$ vertices. Indeed $s\le n/2$ after exchange and $s(n-s)\le 2k+u$ by the triangle inequality for symmetric difference. Pure minimum-edit cuts need not be unique when the distance is macroscopic.

## 2. Asymmetric internal-edge concentration

Write $a=|A|\le b=|B|$, $\gamma=(b-a)/2$, and assume $a>0$. Write $I_Z$ for the internal edge count on side $Z$. Let $R$ be the largest side length of an all-missing square between $A,B$, or zero in the absence of omissions.

**Theorem A2.** Every nearest cut satisfies
$$
 I\le\frac{\gamma}{a}D+
       2DR\left(\frac1b+\frac{1+\gamma/a}{a}\right).
 \tag{4}
$$
If $\gamma>0$ one also has
$$
 I_A\le\frac{2D^2}{b(\gamma+1/2)},\qquad
 I_B\le\frac{\gamma}{a}D+
            \frac{4(1+\gamma/a)D^2}{a\gamma}.
 \tag{5}
$$
In particular, on nondegenerate cuts with $D=o(n^2)$ the error in (4) is $O(D^{3/2}/n)=o(D)$ when $D>0$. With macroscopic imbalance the error in (5) is $O(D^2/n^2)$. In a balanced cut the linear term vanishes. For a smaller-side fraction approaching $\alpha_*$ the sharp first-order upper coefficient is $(1-2\alpha_*)/(2\alpha_*)$.

*Proof.* For any vertex its internal and cross original neighborhoods form a completely missing cross rectangle, since a pair of neighbors cannot close a triangle. Thus $i_v c_v\le D$ and $\min(i_v,c_v)\le R$. Write $m_v=w-c_v$ for a vertex on side $Z$ opposite a side of size $w$. On every internal edge the two cross neighborhoods are disjoint, so one endpoint belongs to $T_Z=\{v:m_v\ge w/2\}$. In particular $|T_Z|\le2D/w$ and $I_Z\le\sum_{T_Z}i_v$.

Put $d=(z-w)_+/2$. If $c_v\le R$, (3) on a singleton gives $i_v\le c_v+d\le (d/w)m_v+(1+d/w)R$. If $c_v>R$ then $i_v\le R$ and the same inequality holds. Sum over the deficient endpoints $T_Z$, using $\sum_{T_Z}m_v\le D$, and add the two sides. Since $R^2\le D$, this proves (4) including its stated error.

All vertices of $A$ have $c_v\ge\gamma+1/2$, hence $i_v\le D/(\gamma+1/2)$. The size bound for $T_A$ gives (5) on $A$. On $T_B$ only an endpoint with $i_v>(\gamma/a)m_v$ can produce excess over the main term. Such a vertex has $i_v>\gamma/2$, so $c_v\le2D/\gamma$. Its excess is at most $(1+\gamma/a)c_v$ by the singleton bound. Multiply by $|T_B|\le2D/a$ to finish. ∎

**Decomposition.** Deleting the vertices with more than $u$ missing neighbors takes at most $2D/u$ deletions. For $0<u< a/2$, the remaining parts are independent, and each remaining vertex is missing at most $u$ neighbors in the opposite remaining class. Thus for $D=o(n^2)$ and $a$ macroscopic one may take $u=\sqrt D$ when $D>0$. These estimates do not promise a perfect induced biclique after deleting $o(n)$ vertices: deleting a spanning matching from $K_{m,m}$ uses $m$ edits, and a core retaining all but $o(m)$ vertices must retain a missing pair. Its dense connected bipartite core has the inherited bipartition up to exchange (for large $m$, each pair in the same remaining side has a common neighbor).

There is extra rigidity in the sharp case of (4). Suppose $a/n$ tends to a point strictly between zero and $1/2$, $0<D=o(n^2)$, and $I/D-\gamma/a\to0$. Let $X\subset B$ consist of vertices with $c_v\le\sqrt D$. Then $|X|=(1+o(1))D/a$. All but $o(D)$ omissions and all but $o(D)$ internal edges are incident to $X$. Its mean internal degree is $\gamma+o(n)$. Indeed (5) gives $I_A=o(D)$. Edges in $B\setminus X$ have an endpoint in $T_B\setminus X$ with $i_v\le\sqrt D$, so their number is $o(D)$. Now $I_B\le(\gamma+\sqrt D)|X|+o(D)$ and $|X|\le D/(a-\sqrt D)$. The assumed saturation forces the size estimate and $\sum_X m_v=(1-o(1))D$. Finally $e_H(X)\le |X|^2/4=o(D)$; summing internal degrees in $X$ proves the mean assertion.

**Sharpness and wrong-cut obstruction.** If the residual graph is $K_{x,y}$ plus $z=n-x-y$ isolates, its minimum cost under all switches is
$$
 \min\{xy,xz,yz\}.
 \tag{6}
$$
In fact splitting a residual independent false-twin class changes the switching cost by a strictly concave quadratic in its flipped size when the other classes are fixed. This follows from $s(n-s)-2e_{R_0}(S,S^c)$, since only the first term is quadratic. Thus a minimizing switch takes whole classes. Switching one endpoint class exchanges the original disagreement rectangle with a rectangle to the isolate class; switching the isolate class alone instead gives all three rectangles and cannot improve. This proves (6), including uniqueness up to complementary switches if $x,y>0$ and $z>\max(x,y)$.

For (4), take $t=o(n)$ vertices $X$ on the larger side of a reference cut, $t\ge1$, opposite side size $a$, and fix $Y\subset B\setminus X$ of size $s=\lfloor(b-a-t)/2\rfloor\ge0$. Begin with all cross edges to $B\setminus X$, and join $X$ internally precisely to $Y$. This graph is triangle-free, and its disagreement graph is the rectangle $X\times(A\cup Y)$. The remaining group has size $b-t-s\ge a+s$, and for nondegenerate macroscopically unbalanced cuts and large $n$ it also exceeds $t$. Thus the specified cut is nearest by (6). Here $D=at$ and $I=st$, reaching the leading coefficient $\gamma/a$ for every fixed limiting $a/n\in(0,1/2)$.

For the inherited four-class construction on $26r$ vertices the deletion from $K_{3r,23r}$ is precisely a $2r$ by $7r$ rectangle, leaving $17r$ residual isolates. Hence its specified cut is uniquely nearest. The explicit order beats that biclique by at least $r^2(79r^2+753r-80)/2$. Thus even the unpenalized persistence comparison on the nearest cut fails in general. The unrestricted adaptive statement can still choose another split. [Order and finite proof](../asymptotic-rigidity/COUNTEREXAMPLES.md)

## 3. Integrality and compactness of nearest cuts in the limit

Let $W$ be a symmetric $[0,1]$-valued graphon on an atomless probability space with $t(K_3,W)=0$. For a measurable $f\in[0,1]$ put $s=\int f$, $h=\int W/2$, and
$$
 J_W(f)=h+s(1-s)-2\int f(x)W(x,y)(1-f(y))\,dx\,dy .
$$
On $f=1_A$ this is unordered edit density to the biclique $A,A^c$. Let $m(W)$ be its infimum over fractional $f$.

**Theorem A3 (stable integrality).** A minimum exists, all minima are indicators, and for every $f$
$$
 J_W(f)-m(W)\ge (3-2\sqrt2)\left(\int\min(f,1-f)\right)^2.
 \tag{7}
$$
If $W_n\to W$ in cut norm after alignment and indicator cuts $A_n$ have costs $m(W_n)+o(1)$, some subsequence of the aligned cut indicators converges strongly in $L^1$ to a nearest cut of $W$. Here $W_n$ may be any triangle-free graphons, including finite step graphons. No degree lower bound or prior biclique approximation is necessary.

*Proof.* Bounded $[0,1]$-valued functions are sequentially weak-* compact on the standard unit interval. In this topology $J_W$ is continuous: approximate $W$ in $L^1$ by finite sums of rectangle indicators and bound the integrated error by the $L^1$ approximation error, uniformly in $f$. This gives a minimizing $f$.

Write $g=\min(f,1-f)$, $m=\int g$, $w=\int W(x,y)g(x)g(y)$. For $0\le u\le g$ both $f\pm u$ are feasible, and their mean objective is
$$
 J_W(f)-(\textstyle\int u)^2+2\int W(x,y)u(x)u(y).
$$
Taking $u=g$ gives a deficit at least $m^2-2w$. For almost every vertex $x$ the set $N(x)=\{y:W(x,y)>0\}$ is independent modulo null pairs, by the zero triangle density and Fubini. Its $g$-mass has weighted supremum at least $w/m$ when $m>0$, since $W\le1$. Use $u=g1_{N(x)}$ along a sequence approaching that bound. The quadratic kernel term is zero, giving deficit at least $(w/m)^2$. For $z=w/m^2\in[0,1]$, the minimum of $\max(1-2z,z^2)$ is $3-2\sqrt2$. This proves (7), and any minimizing $f$ must be binary.

Finally $|J_{W_n}(f)-J_W(f)|\le(5/2)\|W_n-W\|_\square$ uniformly by the layer cake representation of $f$ and $1-f$. Hence the minimum values converge. Any weak-* cluster point of the cuts minimizes $J_W$, so it equals an indicator $1_A$. Testing convergence against $1_A$ and against 1 gives $\int|1_{A_n}-1_A|\to0$ on that subsequence. The finite step-graphon minimum agrees with the usual discrete minimum divided by $n^2$: rounding a split vertex cell of an independent step class to an endpoint weakly improves the objective by separate concavity, as in (6). ∎

One consequence distinguishes two widely separated minimizing cuts from ties caused by relabeling small exceptional sets. If $f,g$ are minimizing indicators on the same representative, apply (7) to their midpoint and expand $J$. For $u=f-g$ this gives
$$
 (\textstyle\int u)^2-2\int W(x,y)u(x)u(y)
   \ge(3-2\sqrt2)\|u\|_1^2 .
$$
Thus a tie between two distinct equal-sized cuts requires a negative adjacency quadratic form in their exchange direction. The result controls the static cut optimization even when the underlying prefix is fractional. A separate comparison with ordered lifetime is necessary to classify unrestricted maximizers.

The accompanying standard-library checker exhausts labeled triangle-free graphs through six vertices and their nearest cuts, verifies the finite identities and bounds, and checks the sharpness construction and the midpoint bound on rational step examples. [Exact checker](verify_minimum_edit.py) · [Recorded output](minimum_edit_checks.json)
