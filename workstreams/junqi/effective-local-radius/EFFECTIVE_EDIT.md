# Actual edit, absorption, and the competition test

All densities of unordered pairs use the square of the vertex mass as denominator. Write $s=D_*$ for the infimum of the edit to a complete bipartite cut whose smaller side has mass $\alpha_*$. These estimates apply to every triangle-free designated prefix, including prefixes with internal originals on the initial cut. They concern an arbitrary chronology and its whole-graph score $q$.

## From the initial cut to a capped core

Choose $0<\tau\le10^{-54}$, assume $0<s\le\tau^2/32$, and take a target-size cut with error $s_0\le 2s$. For an attained minimum one may take $s_0=s$. The following construction uses no optimization of the chronology. An original neighbor denotes a positive-support neighbor, with degrees measured using original edge weights if present. Triangle-freeness forbids almost every pair of neighbors of a root from being joined. All set arguments below are up to null sets.

Mark vertices whose missing degree across the initial cut exceeds $\tau$, measured in whole-graph units. Their mass is at most $2s_0/\tau\le\tau/8$, by counting incidences of missing pairs. The old unmarked parts $A_0,B_0$ both have mass greater than $2/5$, by the [certified split](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md). Keep the old unmarked vertices on their initial sides. Reabsorb a marked vertex opposite an old unmarked part if it misses at most $\tau$ of that part. It cannot qualify twice, since its two positive neighborhoods would enclose an absent rectangle of area at least $(2/5-\tau)^2>s_0$ between the old parts. Any pair placed on the same side shares a positive original neighborhood in the old opposite part, whose mass exceeds $2\tau$. Thus the enlarged ordinary core is bipartite. Leave the other marked vertices exceptional.

Let $r$ be the remaining exceptional mass and $w$ the mass reabsorbed on a side different from its original one. Every remaining exception omitted more than $\tau$ from its original opposite unmarked part. Every switched vertex omitted **all** of its original opposite unmarked part. Indeed that whole part is now on the same side as the switched vertex in the bipartite ordinary core. Both charges count one marked and one unmarked endpoint and cannot double-count. Hence
$$
 \tau r+\tfrac25w\le s_0.                                             \tag{1}
$$
Write $U=1-r$, $t=r/U$, $a,b=1-a$ for the proportions *within* the ordinary core with $A$ inherited from the initial smaller side, $p_0=Ua=a/(1+t)$, and $h=|p_0-\alpha_*|$. Let $D$ be its missing cross mass in core units. Holes between retained endpoints that never switched cost at most $s_0$ in whole units. All other ordinary holes touch switched mass and cost at most $w$. The possible change in the smaller part's whole mass is at most $r+w$. These observations give
$$
 r\le s_0/\tau,\quad w\le 5s_0/2,\quad
 D\le (s_0+w)/U^2\le 4s_0,\quad
 h\le r+w,\quad |a-\alpha_*|\le h+r,\quad
 t\le\tfrac{16}{15}s_0/\tau\le\tau/15.                              \tag{2}
$$
In particular $p_0,a\in[.432,.433]$. The largest ordinary missing degree on either side in its own units is at most $(\tau+2s_0/\tau)/U<2\tau$. For both old and reabsorbed vertices, the contribution from the opposite unmarked part is at most $\tau$ and every other possible omission touches a marked vertex. The domain above gives the ordinary hypotheses of [the capped-core theorem](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md).

## The all-fast comparison cut

For a residual root $z$, let $d_A,d_B$ be its original ordinary neighbor masses in core units. Each root misses at least $\tau/U$ on each ordinary side. Set $m=a-\mathbb E d_A$, so $\tau/U\le m\le a$ when $t>0$. At $t=0$ set $m=a$, with all root contributions zero. Put $N=D+tm$, $N'=N/(1+t)^2$. In particular,
$$
 D+\tau t\le N\le D+at .
$$
Two useful bounds on the larger-side degree hold pointwise.
$$
 d_A d_B\le D,\qquad
 a\,d_B\le D+b(a-d_A).                                              \tag{3}
$$
For the first, the rectangle formed by the root's two sets of original neighbors has no ordinary originals. For the second, write $a d_B=d_A d_B+(a-d_A)d_B$ and use $d_B\le b$. This argument also applies to weighted original probabilities since the product of the two rooted edge weights is bounded by the indicator of the absent rectangle. Averaging gives $\mathbb E d_B\le (D+bm)/a$. For any $v>0$, $\mathbb E[d_B\mathbf1_{d_A\ge v}]\le D/v$. These estimates require neither a score assumption nor a particular ratio of $D$ to $t$.

Place all roots on the larger side. Disagreements consist of ordinary holes, missing root-to-$A$ pairs, original root-to-$B$ pairs, and at most half the squared root mass in internal originals. Relocate mass $h$ to meet the prescribed aspect. Only pairs incident to that mass change. Therefore
$$
 s\le h+\frac{D+tm+t\mathbb E d_B+t^2/2}{(1+t)^2}
 \le h+\frac{(1+t/a)D+(1+b/a+t/(2m))tm}{(1+t)^2}
 \le h+\tfrac52 N'.                                                  \tag{4}
$$
The last inequality uses $a\ge .432$, $b\le .568$, $t\le\tau/15$ and $m\ge\tau$. Its constant is independent of the absorption cap. In particular, the same estimate includes original edges among the exceptions and arbitrarily unbalanced relative scales. An alternate bound for $D\ge L t>0$ is $t\mathbb E d_B\le bN/L$.

## An explicit split for every chronology

The [curvature certificate](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md) gives
$$
 \tfrac15h^2\le B_*-F(p_0)\le .24435h^2,\qquad
 |F''|\le .4887\quad\text{on }[.432,.433].
$$
Consequently, for any order with $q\ge B_*-s^2/100$,
$$
 (1+t)^4q\ \ge\ (1+t)^4 F(p_0)-\frac5{76}N^2
              \ \ge\ (1+t)^4F(p_0)-N^2/15 .                         \tag{5}
$$
Indeed $F(p_0)-q\le (h+5N'/2)^2/100-h^2/5$. Maximizing this concave quadratic in $h$ gives $5(N')^2/76$. Conversely, a proof of a deficit of $N^2/15$ from this augmented value would suffice for a whole-graph deficit $s^2/100$. Inequality (5) by itself imposes a necessary test on contenders.

Let $P_0,J,P_2,P_3,P_4$ be the [four-endpoint coefficients](../exceptional-vertex-rigidity/FIRST_VARIATION.md), with original core events sorted first, and $R=F(a)-D^2/2-P_0$. Deleting exceptional witnesses only increases ordinary credits, so the capped-core theorem gives $R\ge0$. Counting endpoint patterns yields $0\le J\le1,\ 0\le P_2\le3/2,\ 0\le P_3\le1,\ 0\le P_4\le1/4$. For every contender the exact expansion and $F(a)\le B_*$ imply
$$
 0\le R\le 1.01t+.02s^2.                                            \tag{6}
$$
In fact subtract $(1+t)^4 q\ge(1+t)^4(B_*-s^2/100)$ from $F(a)-D^2/2+t+3t^2/2+t^3+t^4/4$. The restrictions (2) bound each positive coefficient by its stated allowance. The [ordinary internal-clock estimate](../second-order-rigidity/POSITIVE_COLUMN_DEGREE.md) gives full biclique path regret at most $R+3\sqrt D(a^2+b^2)/2\le R+\sqrt D$. Thus on this domain any contender has path regret below $10^{-8}$. In particular it obeys $x\le .005$ through $y\le.49$ and $x\ge .31$ from $y\ge .52$, by the [priority rectangle bounds](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md). The [strengthened ordinary receipt](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md) then yields $I_++I_-/2+.004X_D\le R$, where $X_D$ is the integral of the sum of the two radii at the ordinary fills.

For $t>0$, (5) gives the following first-order lower test with no upper bound on $D/t$.
$$
 J\ \ge\ 4B_*-.22h-1.75t+\frac Rt+\frac{11}{30}\frac{D^2}{t}.       \tag{7}
$$
Indeed $N^2\le2D^2+2a^2t^2$. Since $a-p_0=p_0t$, the mean value theorem gives
$$
 \frac{(1+t)^4 F(p_0)-F(a)}{t}
 \ge 4B_*-4(.24435)h^2-.4887\,p_0(h+p_0t)
 \ge 4B_*-.22(h+t).
$$
Subtract the multiple-exception coefficients in (5), using
$3/2+t+t^2/4+2a^2/15+.22\le1.75$. This proves (7). As an application, an independent averaged-root estimate of the form $J\le4B_*+e-c\mathbb E d_B$ with $c>0$ would imply
$$
 c\mathbb E d_B+ R/t+(11/30)D^2/t\le e+.22h+1.75t.
$$
### An effective larger-side mean and exceptional mass estimate

The [quantitative repair of one distinguished star](EFFECTIVE_ROOT_CLOCK.md) and [ideal-star modulus](IDEAL_ROOT_MODULUS.md) supply an off-face upper for this comparison. Write $H=3s/\tau$ and $e=H^{1/24}$, so $D+R\le H\le1$, $h\le H$ and $t\le H$ by (2) and (6). For each actual residual root, the repair supplies an ideal star of the same aspect whose larger-side original degree differs by at most $20e$, and whose score satisfies $J_{{\rm ideal},z}\ge J_z-200e$. The repair only demotes originals, so the projected root still misses at least $\tau$ on each side. It preserves all ideal ordinary credits.

Put $J_f=4F(a)-aF'(a)$. On the larger-side axis the ideal upper is $J_f+|F'(a)|$ less at least $\min\{.01d_{B,\rm ideal},\tau^3/6\}$. Indeed $a^2-ad/2-d^2/6$ increases in $a$ and decreases in $d$ on $a\ge.432$, $0\le d\le.568$, giving the lower bound $.432^2-.432(.568)/2-.568^2/6>.01$. On the other original axis the same assertion holds with $d_{B,\rm ideal}=0$. Thus the ideal upper subtracts at least $(\tau^3/4)d_{B,\rm ideal}$, since $d_{B,\rm ideal}\le b\le .568$. Further,
$$
 J_f+|F'(a)|\le 4B_*+.71(h+t),
$$
by $|a-\alpha_*|\le h+p_0 t$. After averaging the actual score and applying (7), one obtains, for *all* contenders with $t>0$,
$$
 \frac{\tau^3}{4}\mathbb E d_B+\frac Rt+\frac{11D^2}{30t}
 \le 201e+.93h+2.46t,\qquad
 \mathbb E d_B\le \frac{820}{\tau^3}(3s/\tau)^{1/24}.                \tag{8}
$$
Each application of the projection concerns a single rooted score, which suffices since the resulting upper depends only on actual degrees. Both degree and score errors are included. Formula (8) makes no assumption on $D/t$.

The following estimate controls the fraction of roots with a near-maximizing ideal comparison. Set
$$
 G_z=J_f+|F'(a)|+200e-J_z\ge0 .
$$
The ideal-star upper, (7) and $h,t\le H\le e$ give $\mathbb E G_z\le204e$. For $e\le \lambda\le 10^{-9}\tau^3$, discard at most $204e/\lambda$ of the conditional root mass. Each remaining root has a projected ideal star with $J_{{\rm ideal},z}\ge J_f+|F'(a)|-\lambda$. Since $|F'(a)|\le .4887(h+.433t)\le e\le\lambda$, the ideal-star modulus is applicable with tolerance at most $\lambda$. Its actual contact masses and the actual radius $y$ then satisfy
$$
 \begin{aligned}
 d_B(z)&\le 100\lambda+20e,\\
 \sup|C_B-y|&\le (10^7\lambda/\tau)^{1/3}+20e+4H^{1/6},\\
 a-C_A&\le 2\cdot10^5\lambda/v+20e
     &&\text{at cuts with }y\ge v,\quad 8H^{1/6}\le v\le .47,\ v>0 .
 \end{aligned}                                                         \tag{9}
$$
The last line uses the ideal radius $y_*\ge v/2$. The projection gives timewise errors of at most $20e$ in each contact CDF and $4H^{1/6}$ in each radius. One may take $\lambda=H^{1/48}$ when that choice is in range. Apply Markov's inequality to the actual, measurable $G_z$. This bounds the exceptional mass without choosing a joint realization of the ideal stars.

## A positive larger-side mean without competition

Here is a binary family on the target split. In the smaller side designate a set $E$ of mass $0<e<\min(\tau,\tau^2/4)$, and in the larger side a set $Y$ of mass $1/8$. Delete exactly $E\times Y$. Its actual target edit is $s=e/8$ and the displayed cut is uniquely nearest, up to exchanging the two colors. To check uniqueness orient any change as a swap of mass $0<v\le1/2$. The cost change is $v(1-v)$ minus twice the original disagreement mass across the boundary of the swap. The latter mass is at most $v/8$ since the maximum disagreement degree is $1/8$. The change is consequently at least $v/4>0$.

Only $E$ is marked, every vertex of $E$ fails both reabsorption tests, and the enlarged ordinary core is complete. One has $D=0$, $d_A=0$, $d_B=(1-\alpha_*-1/8)/(1-e)>.44$ identically on $E$. This rules out an unconditional estimate $\mathbb E d_B=o(1)$ from actual edit or bounded $D/t$. It is consistent with (3) and says nothing about a violation by the optimized chronology.

## Finite rounding

For the equal independent blow-up of a finite graph $G$, let $D_W(u)$ denote its minimum unordered edit over cuts of smaller mass $u$, and write $D_n$ for the normalized finite edit at $k=\lfloor\alpha_*n\rfloor$. Then $D_W(k/n)=D_n$ and $|D_W(\alpha_*)-D_n|\le |\alpha_*-k/n|<1/n$. To see this, record the fractions $x_i$ of the vertex blocks on the smaller side. At fixed sum the cut cost is
$$
 |E(G)|/n^2+u(1-u)-2n^{-2}\sum_{ij\in E(G)}(x_i+x_j-2x_i x_j).
$$
As two fractions move by opposite amounts the cost is concave, so an endpoint of their allowed interval has no larger cost. Repetition leaves at most one fractional block, hence none at integral $un$. Changing target mass thereafter toggles at most the amount moved in unordered pair units. [Full finite comparison](../low-degree-attachment-rigidity/FINITE_EDIT_TRANSFER.md)

### Exact lift of a finite chronology

Let $n\ge3$, $N=\binom n2$ and $H$ be the triangle-free designated prefix of a full edge order $\pi$ on $n$ vertices. Denote its number of originals by $h_n$. If $b_i,d_i$ are the birth and first-triangle indices of an original pair $i$, its reward is $d_i-b_i$ and $d_i>b_i$. There is a feasible marked order on the equal independent blow-up $W_H$ of exact value
$$
              V_{\rm lift}=\frac{Q_H(\pi)-h_n/2}{n^4}.                  \tag{10}
$$
Here the graph containing *all* designated originals is triangle-free. Subsequent edges may be in any order permitted by $Q^*(H)$. [Finite score convention](../TRANSFER.md) · [Marked-order feasibility and value](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

To construct the lift, give each of the $n$ labels vertex mass $1/n$ and let $\Delta=2/n^2$. Each distinct-label unordered base pair has ordered sampling probability $\Delta$. If its base index is $j$, conditionally give its births the uniform law on $[(j-1)\Delta,j\Delta]$. All within-label pairs are absent from the prefix and have births uniform in $[N\Delta,1]$, an interval of length $1/n$, exactly their total sampling probability. The resulting unconditional birth is uniform and threshold $h_n\Delta$ gives precisely $W_H$. For a suffix pair use its birth as its death tag. For each original give the whole block the conservative tag $(d_i-1)\Delta$, the beginning of its finite first-triangle block. The tag is no earlier than any birth in that original block. For a triple of distinct base labels containing $i$, its maximum finite edge index is at least $d_i$, so a birth in that triple is almost surely at least the tag. A triple involving $i$ and any repeated base label contains a within-label pair, born after every original tag. This verifies all triangle inequalities of the marked law, even when sampled vertices occupy equal blocks. Extra witnesses are accounted for by these same triple constraints.

The expected tagged lifetime conditional on an original $i$ equals $(d_i-b_i-1/2)\Delta$. Multiply by its probability $\Delta$ and by the graphon normalization $1/4$ and sum. This proves (10) directly, without an exchange of the finite maximum and a limiting supremum. Alternatively, replace each vertex by $k$ independent clones, play the $k^2$ pairs of every base pair in one contiguous block in the finite chronology, and append all within-label pairs. While the block of a later event is processed, any triangle would project to three distinct base labels already present at the end of that event block. Thus every finite original alive after a strictly later event earns all $k^4$ credits at that block, even for *incident* base pairs. Its own block contributes $k^2(k^2+1)/2$ credits since the prefix is triangle-free. Dividing by $(nk)^4$ and sending $k$ to infinity gives the same lower comparison.

### Finite radius and constants

Consequently $Q^*(H)/n^4\le q(W_H)+h_n/(2n^4)<q(W_H)+1/(4n^2)$. Suppose that $q(W)\le B_*-cD_W(\alpha_*)^2$ is available up to a continuum radius $d$, including equality at $d$. When $D_W(\alpha_*)=0$ the complete-cut value is $B_*$. In this equal-block case the continuous finite-dimensional cut cost attains its infimum. As both edit densities are at most $1/2$, squaring is 1-Lipschitz. Whenever $D_n+1/n\le d$, the same bound gives
$$
 \frac{Q^*(H)}{n^4}\le B_*-cD_n^2+\frac{c}{n}+\frac{1}{4n^2}.       \tag{11}
$$
For $d=10^{-1000000}$, $n\ge n_{\rm eff}=2\cdot10^{1000000}$ and $D_n\le d/2$ imply $D_n+1/n\le d$. At $c=1/100$ equation (11) implies the advertised additive constant $C_{\rm fin}=3$ with room to spare. If the continuum hypothesis is open at $d$, the strict inequality $|D_W(\alpha_*)-D_n|<1/n$ still puts the blow-up inside it. No normal-suffix hypothesis, graphon sampling rate, or lower bound on the size of $D_n^2$ relative to $1/n$ is needed. The result concerns the finite designated-original objective. The all-fields homological transfer has its own hypotheses and error estimate. Finite thresholds used directly in (1)–(4) can alternatively take initial smaller mass $k/n$, replacing $h\le r+w$ by $h\le r+w+1/n$.

The bounds (1)–(9) are effective independently of an effective radius for the full chronological theorem. [Exact-rational replay](verify_effective_edit.py) · [Output](effective_edit_replay.log)
