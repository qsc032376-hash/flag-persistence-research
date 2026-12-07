# A compact optimization and an exact reduction to deterministic orders

Write $N=\binom n2$. Times in this note run from 0 to 1 in units of $N$. Pair mass uses **ordered** independent uniform vertices; thus one unit of pair mass corresponds to $n^2/2+o(n^2)$ undirected edges. Scores are divided by $n^4$. Write $C=\lim Q_n/n^4$. The construction below also proves existence of this limit.

## 1. Marking credited deaths restores compactness

A decoration on the unit interval is a symmetric measurable probability kernel on marks $(p,b,d)\in\{0,1\}\times[0,1]^2$. To sample vertices take independent uniform types $X_i$. Conditional on them draw marks independently on unordered pairs from the indicated kernels. There is a scalar $\tau\in[0,1]$. The unconditional birth $b$ is uniform, $p=1_{b<\tau}$ almost surely, $b\le d$, and $d=b$ on suffix pairs. The three marks on a sampled triple must satisfy the following almost surely.

* They do not all have $p=1$.
* For each edge $ij$ of the triple, $d_{ij}\le\max(b_{ij},b_{ik},b_{jk})$.

A death tag gives a lower bound on the first triangle time we claim. Triangle constraints therefore give **upper** bounds on that tag. The prefix graphon is $W(x,y)=\Pr(p=1\mid x,y)$. Put $V=\mathbb E[p(d-b)]/4$.

**Theorem 1.** The maximum of $V$ exists and equals $C$. For a given triangle-free graphon $W$ (symmetric, $[0,1]$-valued, $t(K_3,W)=0$), the maximum with this prefix, up to graphon equivalence, also exists. Denote it by $V_W$. It is the supremum of the subsequential normalized scores of finite orders whose prefixes converge to $W$ in cut distance. At least one sequence realizes equality.

**Proof.** Sample ordered distinct vertices of a finite order uniformly without replacement on each fixed sample size, with marks given by its prefix indicator, $b_e/N$, and $d_e/N$ for originals, using $b_e/N$ as the suffix tag. Here the unscaled first triangle time includes insertion of the edge itself. For fixed sample size all mark laws live on a compact metric space. Along any sequence tending to infinite size take a simultaneous weakly convergent subsequence for all these laws and for the thresholds $h/N$. Consistency gives an infinite jointly exchangeable array. Restrictions to disjoint finite sets are independent in the limit: sampling the two sets separately only risks a vertex collision with probability $O(1/n)$ for fixed sizes. The dissociated Aldous–Hoover representation for undirected arrays of standard Borel marks realizes this law by a kernel of the stated kind, without a global random parameter. This is the exchangeable-array representation theorem, not an independence assumption about edges sharing a vertex. The same compactness proof applies to sequences of kernel laws directly. The marginal birth tends to Lebesgue measure. The tag and triangle inequalities are closed. Membership in the proper threshold interval survives by using the closed conditions $p=1\Rightarrow b\le\tau$, $p=0\Rightarrow b\ge\tau$ and the zero probability of equality. The continuous bounded integrand $p(d-b)$ passes to the limit; the finite factor $N^2/n^4$ tends to $1/4$. Unmarked prefix sample laws specify its graphon up to cut-distance zero, so the constraint specifying $W$ is closed. It is nonempty: sample edges with probabilities $W$, give prefix and suffix uniform births in their respective intervals, and initially take $d=b$.

Conversely sample $n$ vertices of a decoration and sort edges by birth, breaking ties by any fixed rule. The prefix is almost surely triangle-free. For two disjoint pairs $e,f$, if $p_e=1$ and $b_e<b_f<d_e$, the first pair is still alive after the insertion of $f$. Indeed any earlier witness gives a triple with all three births at most $b_f$. Independence of disjoint pairs and uniformity of $b_f$ give event probability $4V$. There are $(n)_4/4$ ordered disjoint undirected pairs. The fraction satisfying the event converges in probability to $4V$: two four-tuples with disjoint supports are independent, and the fraction overlapping is $O(1/n)$. The same variance argument for every fixed finite prefix pattern implies cut convergence to $W$ in probability by the graphon sampling/convergence theorem. Diagonal selection gives deterministic samples approaching $W$ with lower limiting score at least $V$. The compactness upper bound proves the claims, including existence along all sizes for the global optimum. ∎

We use two standard representation results here: O. Kallenberg, *Probabilistic Symmetries and Invariance Principles*, Ch. 7 (joint exchangeability and dissociation), and L. Lovász, *Large Networks and Graph Limits*, Chs. 10–11 (graphon sampling, cut metric and subgraph densities). All other variational comparisons below are proved directly.

## 2. Filling the support and advancing suffix times

Let $S=1_{W>0}$, $s=\int S$, $\tau=\int W$, $\delta=s-\tau$, with integrals over the unit square. $S$ is triangle-free by nonnegativity of the triangle integral. Give the complement of $S$ any deterministic measurable symmetric order $r$ with atomless rank law there. One can use $x+y$ to split positive-measure ties, since its level sets have area zero. Write $J_f$ for the indicator of $S$ together with all complement pairs up through pair $f$ in this order. For any indicator graphon $J$ put
$$
 c_J(x,y)=\int J(x,z)J(y,z)\,dz.
$$
Define
$$
 A(W,S,r)=\int_{S^c}\!\int W(e)\,1_{c_{J_f}(e)=0}\,de\,df .
$$
Here $de,df$ are independent ordered-pair Lebesgue measures. The integrals also include both orientations within the symmetric domains. Order optimizations may use an atomless extension of the prefix's vertex space. Equivalently use the fixed representative with an extra independent uniform coordinate at each vertex, leaving $W$ constant in that coordinate. Indeed equivalent graphons admit a coupling of their vertex spaces under which the two prefix functions agree on almost every pair of coupled points. Given a vertex of the specified representative, its coupled vertex can be sampled from the disintegrated coupling using that extra coordinate. Pull the entire decorating kernel back this way. Thus restriction to one unextended, possibly twin-free presentation is unnecessary.

**Theorem 2 (exact optimization at fixed prefix limit).**
$$
 4V_W=\tau^2/2+\tau(s-\tau)+\max_r A(W,S,r).                 \tag{1}
$$
All positive-density holes *within the support* can be filled before starting the complement order. The original prefix remains $W$. In particular
$$
 V_W\ \le\ V_S-\frac{(s-\tau)^2}{8}.                           \tag{2}
$$
At least one unrestricted maximizer has a deterministic birth order. **Every** maximizing prefix graphon is indicator-valued.

**Proof.** Fix a decoration. Let $a(x,y)$ be the essential infimum of its conditional birth law. It is measurable, e.g. by rational sublevel probabilities. For almost every pair, $S=1$ exactly when $a<\tau$. On almost every triple of vertex types the independent conditional marks satisfy the triangle inequalities on the entire product of their closed supports. Otherwise an open set of violations would have positive product probability. In particular, for each supported original mark on $xy$ and almost every $z$,
$$
 d_{xy}\le\max\{b_{xy},a(x,z),a(y,z)\}.                         \tag{3}
$$
The infima are reached in the compact conditional supports. The Fubini quantifiers here suffice simultaneously for any finite sampled set. Equation (3) retains both the one-suffix and the two-suffix witnesses.

Order $S^c$ by increasing $a$, resolving ties with $x+y$. The lexicographic order has atomless ranked position (only countably many positive-area levels of $a$ need splitting). For a pair $f$ outside $S$, all pairs in $J_f$ have $a\le a(f)\le b_f$, with $b_f\ge\tau$. Thus an original edge with $d_e>b_f$ has $c_{J_f}(e)=0$ by (3). In fact $d_e>a(f)$ suffices. Divide the successful-pair probability $4V=\Pr(p_e=1,b_e<b_f<d_e)$ according to the event pair $f$. Original events contribute at most $\tau^2/2$ by independent uniform births. Suffix events inside $S$ contribute at most $\tau\delta$. Events outside $S$ contribute at most $A(W,S,r)$ by (3). This proves the upper comparison with a specific order.

For the reverse comparison take any $r$. In a sample first insert the original edges, drawing their indicators conditionally with probabilities $W$. Next fill all remaining sampled pairs of $S$, then insert the complement in order $r$. Prefix and fill events attain the first two terms in the limit since $S$ is triangle-free. At a complement event $f$, a sampled original $e$ with $c_{J_f}(e)=0$ survives almost surely for disjoint $e,f$, including possible witnesses at the two endpoints of $f$. To justify the last point, integrate over the four endpoint types. For almost every $e$ and endpoint $z$ of $f$, a triangle witnessed by $z$ forces its completion rank at $z$ to be at least the essential infimum over $z'$ of the two witness ranks' maximum (give $S$ rank zero). For a fixed $e$, the independent complement rank of $f$ has no atom at this infimum. Above the infimum the codegree is positive, and below it an endpoint witness is a null event by Fubini. The same argument covers all other vertices. Equivalently, use that essential infimum as a credited death, floored by the edge's birth. It obeys the triple constraints almost surely. Randomizing births uniformly within the prefix and fill intervals and ranking $r$ in the remaining interval gives a uniform clock; zero-length intervals are simply omitted. Theorem 1 now gives the claimed lower value with prefix $W$. Starting the upper comparison from an attaining decoration proves attainment of the maximum in (1).

Apply (1) with prefix $S$. Since $W\le S$, the integral term only increases. The difference of the two displayed prefix-plus-fill terms is $(s-\tau)^2/2$ before division by four. This proves (2). If $V_W=C$, then $\delta=0$. In that case use any deterministic atomless order inside $S$ followed by the maximizing $r$; its value attains $C$. ∎

**Equality information.** Let $L(t)=\Pr(p_e=1,d_e>t)$ for an attaining decoration. If $W=S$ and the decoration is globally optimal, then $L(a(f))=L(b_f)$ for almost every complement event and mark. Indeed the original complement event contributes $L(b_f)$, while (3) credits at least $L(a(f))$ after advancing it; all differences in the proof are nonnegative. Random suffix timing can span an interval of the clock only if the aggregate credited survival curve has no drop across it. This condition concerns disjoint event pairs and allows plateaus.

## 3. The remaining deterministic functional

For an indicator prefix and a deterministic uniform birth rank $r$ on all pairs (with $S=1_{r< s}$ modulo null sets), let $J_t=1_{r\le t}$. The largest score available for this order is
$$
 \mathcal V(r,s)=\frac14\int_0^1\int 1_{r(x,y)<\min(t,s)}
                    1_{c_{J_t}(x,y)=0}\,dx\,dy\,dt .            \tag{4}
$$
Indeed the largest admissible death at $xy$ is the maximum of its birth and the essential infimum in $z$ of $\max(r(x,z),r(y,z))$. Integrating survival gives (4); the single threshold time for each edge has zero time measure. This supplies a maximization over a single deterministic symmetric order function and a scalar. No fixed finite bound on the number of vertex types is known. The finite disjoint-pair hierarchy instead gives approximations with a growing number of types. [Finite hierarchy](../../../phases/persistence_phase8/README.md)

**Compactness in edit distance at the optimum.** For any sequence with score tending to $C$, every cut-convergent prefix subsequence has an indicator limit by Theorems 1–2. After measure-preserving relabeling convergence to this limit also holds in $L^1$. To see this, approximate the indicator $S$ in $L^1$ by finite linear combinations of rectangle indicators. Cut convergence then gives $\int W_n S\to\int S^2$ and $\int W_n\to\int S$. Since $S$ is binary, $\|W_n-S\|_1=\int W_n+\int S-2\int W_n S\to0$. Common atomless pullbacks or measure-preserving rearrangements give the same distance infimum. This rules out genuinely fractional cut limits of extremizing sequences without prescribing any particular deterministic graphon.

## 4. What vanishing random sprinkling tests

Let $H\subseteq T$ be indicator graphons with $T$ triangle-free and define $W_\epsilon=H+\epsilon(T-H)$ for $0<\epsilon\le1$. Set $h=\int H$, $s=\int T$. Then
$$
 \lim_{\epsilon\downarrow0}4V_{W_\epsilon}
 =h^2/2+h(s-h)+\max_r A(H,T,r).                              \tag{5}
$$
This right-hand side is four times the **completion-first envelope** for designated prefix $H$ and intermediate support $T$. Indeed every positive sprinkling has exactly support $T$. In (1) the prefix masses converge and each integral changes by at most $(1-s)\|W_\epsilon-H\|_1$, uniformly in the order. In the forced schedule through $T$, all original pairs survive until $T$ is complete. For the subsequent complement apply precisely (3), with all pairs of $T$ already present. Advancing complement times to their conditional infima and resolving ties gives the upper bound by $A(H,T,r)$; sampling the deterministic complement order gives attainment. More explicitly an attaining order for the endpoint integral can also be obtained by compactness with a second discrete tag for membership in $T$, the closed prefix constraints at cuts $h,s$, and the same purification on $T^c$. Weak equivalence of the two nested indicator functions is specified by joint finite pattern laws, as in Theorem 1.

Thus completion first is optimal at the level of envelopes exactly when there is right continuity under this sprinkling. Although $W_\epsilon\to H$ in $L^1$, strict jumps are possible. If $T$ is a biclique of split $p$ and $V_H\ge B_*$, the jump at $H$ must be at least $B_*-F(p)+(s-h)^2/8$ by (2). Establishing absence of these jumps **at the benchmark level** would eliminate every genuinely incomplete bipartite maximizing support. It would leave the nonbipartite case. A connected four-type example below shows why an unconditional continuity argument cannot work. [Explicit discontinuity](COUNTEREXAMPLES.md)
