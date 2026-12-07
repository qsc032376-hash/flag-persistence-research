# Death ranks, scalar symmetrization and disjoint-pair constraints

Use ordered pair probabilities on the unit square. An unordered pair then occupies asymptotically $n^2/2$ slots per unit of probability, and an ordered edge/event pair occupies $n^4/4$ per unit. A designated original support $S$ is a symmetric indicator graphon with zero triangle density. Write $\tau=\int S$. The zero-mass case has value zero. All kernels may be represented on an atomless extension of their vertex space.

## The compact starting problem

An edge has marks $(p,b,d)$ for originality, birth and **credited** death. On a sampled triple we require no three original edges and $d_e\le\max(b_e,b_f,b_g)$ for each original $e$. Birth has uniform marginal, $p=1_{b<\tau}$ and $b\le d$; on suffix edges take $d=b$. Sample laws are jointly exchangeable and dissociated (restrictions on disjoint vertex sets are independent). The consistent finite-dimensional laws form a compact space in joint weak convergence with these closed constraints. For the prefix threshold use closed implications and the zero mass of a single birth time. Dissociation survives since products of bounded continuous test functions on disjoint sets pass to limits. The score $\mathbb E[p(d-b)]/4$ is continuous. Actual deaths in finite orders provide feasible subsequential limits. Conversely ordering a vertex sample by birth credits every successful disjoint original/event pair; overlaps affect $O(n^3)$ pairs. This yields the unrestricted maximum $C_*$ and an upper semicontinuous fixed-prefix envelope $V_W$ in the graphon cut metric. Compactness concerns decorations. A sparse inserted matching can change order-$n^4$ lifetime, and the actual score is not continuous on unmarked birth-order limits.

We use the previously proved purification theorem. For $S=1_{\{W>0\}}$ it gives $V_W\le V_S-(\int(S-W))^2/8$ and a deterministic optimal suffix order for indicator prefixes. The proof takes conditional essential infima of edge clocks, enforces the two witness inequalities on almost every triple, resolves ties measurably and samples an order back. Thus it suffices to optimize over indicator $S$ for the unrestricted maximum. [Compactness, purification and sampling proofs](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md) · [Matching obstruction](../asymptotic-rigidity/COUNTEREXAMPLES.md)

## D1. A variational formula with no birth clock

Give each original $e$ a rank $u_e$ uniform conditional on $e\in S$. Give each remaining pair $f$ a price $s_f\in[0,1]$. On almost every triple the constraints are as follows.

* For two originals $e,e'$ and a suffix $f$, require $s_f\ge\max(u_e,u_{e'})$.
* For one original $e$ and two suffixes $f,g$, require $\max(s_f,s_g)\ge u_e$.

Then
$$
 4V_S=\tau^2/2+\tau(1-\tau)-\tau\min_{u,s}\int_{S^c}s_f\,df . \tag{1}
$$
The minimum can use deterministic measurable symmetric marks on an extension. Allowing pair randomness yields the same optimum.

**Proof.** Take an attaining deterministic suffix order with conditional uniform clock $r$ on $S^c$. Set $r=0$ on $S$. For an original $xy$ write $d_{xy}=\operatorname*{ess\,inf}_z\max(r_{xz},r_{yz})$. These measurable times satisfy the corresponding triangle inequalities almost surely by Fubini. The optimal suffix reward in ordered units equals the measure of disjoint original/event pairs with $r_f<d_e$, by integration of the zero-codegree criterion. Let $H$ be the conditional distribution function of $d$ among originals. Rank their $d$ values with ties split by $x+y$ on the atomless unit-square representative. This gives uniform $u_e$ and $u_e\le H(d_e)$. Assign $s_f=H(r_f)$. Monotonicity gives both triangle constraints. Independence of a random original and random disjoint suffix pair in the continuum gives the suffix reward $\tau\int_{S^c}(1-s_f)\,df$ exactly.

Conversely, sample finitely many vertices and their feasible marks. Insert originals first and suffixes by increasing $s$, with arbitrary tie breaking. At the event $f$ every original with $u_e>s_f$ is still live, since all inserted suffixes have price at most $s_f$ and the triangle constraints prohibit a witness. Conditional uniformity and disjoint-pair independence give the displayed suffix reward as a lower bound in the limit. The original prefix contributes $\tau^2/2$ in ordered units. The same sampling proof works with random pair marks, and comparison with the attaining deterministic construction proves (1). ∎

**Finite palette.** Round both ranks and prices up to multiples of $1/m$, $m\ge1$. Write $O_j$ ($1\le j\le m$) for originals and $N_i$ ($0\le i\le m$) for suffixes. Feasibility means the same two triangle rules with integer indices. Original color masses equal $\tau/m$. Ordering suffix colors increasingly credits every pair $(O_j,N_i)$ with $i<j$. Its ordered suffix reward is $\tau\sum_i(1-i/m)\Pr(N_i)$. Rounding loses at most $\tau(1-\tau)/(4m)$ in unordered score. A binned system need not carry a full clock for this lower comparison, and within-bin deaths receive no additional credit.

## D2. Exact Zykov theorem for scalar edge prices

Consider only the triangle rules, with no prescribed color histogram. Charge $a_j$ for an $O_j$ edge and $b_i$ for an $N_i$ edge, where $b_0\ge\cdots\ge b_m$. The largest mean charge is
$$
  \max\{b_0,\ \max_{1\le j\le m}(a_j+b_j)/2\}.                 \tag{2}
$$
It is attained by an empty original graph with color $N_0$ everywhere or by a balanced biclique with cross color $O_j$ and both diagonal blocks $N_j$.

**Proof.** Sample $k$ types from any feasible law, then form their equipartite blow-up with diagonal blocks of color $N_m$. All repeated-type triples are legal because two identical original cross edges have indices at most $m$. The expected mean charge differs from that of the input by at most the payoff range divided by $k$. It suffices to prove the upper bound for such finite positive weighted templates.

While any original remains, let $j$ be its highest index. Cap every suffix index at $j$; all constraints survive and the charge weakly increases. All diagonal blocks now have color $N_j$ (initially $N_m$ and subsequently recapped only downwards). Suppose a pair of distinct types has color $N_j$. Holding their total mass fixed, the combined contribution from their two diagonal blocks and their mutual block is constant. Their contribution against every other type is affine in the mass transfer. Move all mass to the better endpoint. Deleting a type leaves legal triples; the surviving diagonal color is still legal. This reduces the number of types. If there are at least three types, a highest original $xy$ and a third vertex force at least one of the two incident pairs to have color $N_j$ by the two triangle rules. Thus one can continue until at most two types remain or all originals disappear. In the latter case the charge is at most $b_0$. For two types joined by an original of highest index $j$, the charge is $b_j+2x(1-x)(a_j-b_j)$, bounded by (2). The proposed constructions attain each candidate. ∎

In particular take $a_j=j/m$, $b_i=-i/m$. Equation (2) gives $\int_{S^c}s\ge \int_S u$ in the continuum limit. This first-marginal method has an exact obstruction. For prescribed original bins of mass $\tau/m$, $0\le\tau\le1/2$ (the triangle-free density range), take a **mixture of entire laws**. With probability $2\tau/m$ for each $j$, use the monochrome balanced biclique from (2); otherwise use the empty law. The resulting marginal has suffix mass $\tau/m$ in each positive bin and $1-2\tau$ at zero. It saturates the inequality for these charges and obeys every universally valid linear inequality on single-edge color frequencies. Its formal limiting value in (1) is $\tau(1-\tau)/4$, reaching $1/16$ at $\tau=1/2$. Thus even all first-marginal inequalities together, plus uniform original bin masses, cannot prove $C_*=B_*$. The mixture chooses a single rank for all originals in each realization. It evades precisely the requirement that each component realize the original rank distribution. This sharp limitation concerns linear edge-color marginals; scalar inequalities involving densities of larger patterns are outside it.

## D3. A linear hierarchy that removes the mixture obstruction

Fix $m$, $k\ge4$ and $0\le\tau\le1/2$. Use probability variables on the finitely many triangle-legal colored complete graphs on $k$ labeled vertices. Average over relabelings. Impose the following constraints, writing $X_{ab}$ for the color on a pair and $q_c=\Pr(X_{12}=c)$:
$$
 q_{O_j}=\tau/m,\qquad
 \Pr(X_{12}=O_j,\ X_{34}=c)=(\tau/m)q_c\quad\text{for every }j,c.
 \tag{3}
$$
For fixed $\tau$ these constraints are linear even when $q_{N_i}$ is unknown. Maximize
$$
 L=\tfrac14\left(\tau^2/2+
           \sum_{i<j}(\tau/m)q_{N_i}\right).                   \tag{4}
$$
Let $L_{m,k}$ be the supremum over $\tau$ of these LP values. Then
$$
 \frac{(k)_4}{k^4} L_{m,k}\ \le\ C_*\ \le\
 L_{m,k}+\frac1{16m}.                                         \tag{5}
$$
The right side is valid with finer loss $\tau(1-\tau)/(4m)$ at each fixed density. The LP maxima at fixed $\tau$ decrease weakly as $k$ increases. There is no assumption that an arbitrary feasible finite LP solution is dissociated.

**Proof.** Sample $k$ vertices of an attaining decorated graphon after rounding. Independence on disjoint vertex sets gives (3); the rounding estimate proves the upper bound. For the reverse comparison, independently choose one finite colored graph according to an LP solution. For this graph blow up its $k$ types equally, assigning $N_m$ to all diagonal blocks. Insert all originals first and the remaining pairs in nondecreasing suffix index. For disjoint original/event pairs whose four vertex types are distinct, suffix events receive at least the credits $i<j$. For prefix events, count half of the ordered pairs of distinct originals with four distinct types, since precisely one of each reversed pair contributes in prefix order. The fraction of choices with four distinct types is $(k)_4/k^4$. Conditional on this, (3) gives expected original-original probability $\tau^2$ and each of the mixed probabilities in (4). Consequently the expected lower score of the equal blow-ups is at least the left side of (5); one realization attains at least the expectation. Finite multiplicities tending to infinity realize this continuum lower bound. Taking suprema proves (5). Restricting an exchangeable $(k+1)$-vertex feasible law to $k$ vertices preserves all constraints and the objective. ∎

At fixed $m,\tau$ the decreasing hierarchy even converges to the optimum **of the binned problem at that density**. Along maximizing solutions take a diagonal subsequence of all finite restrictions and use consistency to obtain an infinite exchangeable array. Its ergodic decomposition is a mixture of dissociated exchangeable arrays, equivalently graphon kernels. For each original color $c=O_j$, the random component frequency $P_c$ has $\mathbb E P_c=\tau/m$ and $\mathbb E P_c^2=(\tau/m)^2$ by the disjoint matching constraints. Thus every original frequency is fixed almost surely in the components. Triangle legality holds there almost surely as well. The score (4) is affine in the remaining frequencies, so some component attains at least the limiting LP value. Conversely any eligible component gives a finite feasible law by sampling. This establishes exactness without imposing independence identities for all larger patterns. Formula (5) gives a uniform two-parameter approximation to the unrestricted coefficient, but evaluating a fixed small palette need not distinguish it from the benchmark.

[Independent small-instance checks](verify_ordered.py) · [Recorded checks](ordered_checks.json) · [Additional independent-class mass transfers](SYMMETRIZATION.md)

### An exactly solvable two-bin test

At $\tau=1/2$, $m=2$, the unrestricted **binned** maximum (4) on dissociated kernels is $9/256$. The global mixture used to test first marginals instead gives $3/64$. At $k=4$, a separately replayable LP dual bounds (4) by $7/128$, illustrating that the first finite level still has slack. None of these is a bound on the continuous problem without the rounding allowance.

For the exact binned maximum, triangle-free density $1/2$ forces the balanced complete biclique. Indeed, if $W$ is the conditional original adjacency and $g$ its degree, adjacent types have disjoint support neighborhoods almost surely, hence $g(x)+g(y)\le1$ on original pairs. This gives $2\int g^2\le\int W=1/2$, while Jensen forces $g=1/2$ a.e. Two typical adjacent types therefore have complementary neighborhoods of mass $1/2$ on which their incident edge probabilities are one. Both neighborhoods are independent; degree $1/2$ then forces all cross pairs. This argument allows pair-random colors.

Every suffix has price at least 1 by the two-original rule. Let $a,b$ be the fractions of the two sides incident with positive conditional mass of original color 2 neighbors. Then $ab\ge1/2$ because half the originals have color 2. An internal pair touching such an endpoint must have price 2 almost surely: integrate its two-original constraint over the positive mass of color-2 opposite neighbors. Hence suffix color 1 has total mass at most $[(1-a)^2+(1-b)^2]/4$. Put $x=1-a$, $y=1-b$. Both are at most $1/2$. Since
$$
 (x+y-xy)^2-x^2-y^2=xy(2-2x-2y+xy)\ge0,\qquad x+y-xy\le1/2,
$$
its mass is at most $1/16$. This is attained by assigning color 2 to all originals at half of one side, keeping the full opposite side incident. Color the untouched internal block on the first side $N_1$ and all other suffixes $N_2$. Equation (4) gives $1/32+1/256=9/256$. The mixture has $q_{N_1}=1/4$ and gives $3/64$ instead. This example isolates a specific common-neighbor constraint that a global mixing variable retains only on average. The LP checker evaluates every dual inequality exactly from all 4,233 legal labeled four-vertex colorings. [Dual multipliers](ordered_lp_dual.json)
