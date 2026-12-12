# The leading static cost for arbitrary diffuse binary masks

**PROVED — RESTRICTED CLASS, analytical.** Keep whole-graph masses $a=\alpha_*$, $b=1-a$ and a population of exceptions of mass $r\downarrow0$ on the fast side. The ordinary bipartite graph omits a measurable mask $H_c\subset A\times B_0$, $|B_0|=b-r$. Let $D=|H_c|\to0$, and let $\kappa$ be the maximum missing mass at a single ordinary row or column in whole-graph vertex units. Assume
$$
                   \kappa=O(r^2+D).
$$
There may be any number of exceptional types. Every exceptional vertex has original neighbors only in $A$ among ordinary vertices, with maximum such degree tending to zero. The internal exceptional graph is arbitrary subject to triangle-freeness. Define $K_r$ below. The unrestricted leading lifetime of this prefix is
$$
 q(H)=B_*-\frac{a^2}{2}r^2-DK_r+o(r^2+D).                        \tag{C6}
$$
The expansion is uniform in the sequence sense for each fixed constant in the cap bound. When $r^2=o(D)$ it determines the order-$D$ coefficient, without resolving a subleading order-$r^2$ term to error $o(r^2)$. When $D=o(r^2)$ the precise spatial arrangement is unnecessary at quadratic order. The error is for the continuum objective; the band application has a separately evaluated constant. [Exact band calculation](TWO_CLASS_RESIDUAL_MODEL.md)

For $D>0$ make the missing cross pair a random pair by dividing its restricted pair measure by $D$. Let $U_A,U_B$ be rank maps uniform on $[0,1]$ for ordinary rows and columns, respectively, under their individual *vertex* measures. They may be chosen on an atomless refinement. Their joint law conditional on a missing pair generally has different marginals. At the optimal full-biclique internal clock $s$, let $x_*(s),y_*(s)$ be the two radii, in whole-graph units. Define
$$
 K_r=\inf_{U_A,U_B}\int
 \Pr\{U_A>x_*(s)/a,\ U_B>y_*(s)/b\mid H_c\}\,ds.                 \tag{C7}
$$
Set $DK_r=0$ for $D=0$. This is an order optimization on two marginal rankings for a *known* kernel and cost. It imposes no common exceptional attachment order in the original problem. In particular it is computed on the undeformed optimal ordinary path, regardless of how the optimizing filtration changes its core order.

**Proof of the upper.** Put $T=r^2+D$. Restrict to sequences with $q(H)\ge B_*-O(T)$; the lower bound below ensures that this suffices for optimizers. Use the core-unit normalization, clocks and slacks of (C2)–(C5). Since the noncore credits cost $O(r)$ and $\kappa\to0$, the core path converges to the optimal limit and $\int(g_A+g_B)ds=o(1)$, just as there. The total live leakage from active endpoints after reserving slack is $o(\kappa)=o(T)$ (an additive $O(\kappa^2)$ is included). These conclusions require no comparison of $r^2$ with $D$.

Rank ordinary vertices by the chronological order of first internal activation. The active sets are nested, so at almost every internal coordinate a side's actual active vertices fill an initial interval of vertex ranks, after splitting any ties consistently. This also follows by applying the construction first to a finite sample. The mask mass counted as inactive at idealized radii $x,y$ on the *realized* internal path exceeds the mask mass in the true inactive rectangle by at most $O(\kappa(g_A+g_B))$: the difference consists of extra active vertices of precisely these excess masses. Changing thresholds on either rank by $\epsilon$ changes the total (unnormalized) missing-pair weight by at most $O(\kappa\epsilon)$. The realized core paths converge uniformly, after linear rescaling of their clock intervals, to $x_*,y_*$. Core units and whole-graph units differ by factors tending to one. Therefore the actual unnormalized mask loss integrated in core units is at least
$$
                      D K_r / (1-r)^2-o(T).
$$
Indeed the clock rescaling differs from one by $o(1)$ and costs $o(D)$, while the rank displacement costs $o(\kappa)$. The chosen ranks can depend on the entire filtration. Taking their infimum in (C7) is thus valid.

Reserve any fixed fraction $\gamma<1$, $\gamma>0$, of this static loss and fraction $1-\gamma$ of the typical root-witness rectangle, as in (C2). There exists a sequence-dependent error $o(T)$ such that
$$
 \Delta=F(a_c)-P_0-\gamma DK_r/(1-r)^2+o(T)
     \ge I+c\int S\,ds+(1-\gamma)\int E_z\,ds\ge0,
$$
where $c>0$ is fixed. The signed one-root upper from (C5) applies to this budget even when $T\gg r^2$. To see the qualitative step in that range, a root exceeding $J_f(Y)+o(\sqrt\Delta)+O(\kappa)+O(\Delta^2)$ by a fixed positive multiple of $\sqrt\Delta$ has limiting reward at least $4B_*$. Rooted compactness then places that root on the same empty-root maximizing face, proving the activation convergence used to control its positive excess. If $\Delta$ is so small that $O(\kappa)$ already dominates the excess, this is already the required bound. Equivalently the direct signed proof applies sequentially to any offending choice of roots after increasing the absolute $O(\kappa)$ constant. This argument uses a single root at a time. It does not assume that every root in a merely competitive, nonoptimal order follows the equality schedule.

For $D=O(r^2)$ the proof of (C1) now applies verbatim, with $K$ replaced by $K_r$, a bounded number possibly varying with $r$. A putative fixed positive quadratic violation forces $J\to4B_*$ and hence $P_2\le ab/2+o(1)$. For $r^2=o(D)$ simply bound $P_2=O(1)$. Maximizing $-\Delta+t\sqrt{2I_f I}+t\,o(\sqrt\Delta)+O(t\kappa+t\Delta^2)$ costs $O(t^2)+o(T)$ using $I\le\Delta$, $t=r/(1-r)$ and $\Delta\to0$. The cubic and quartic coefficients are bounded as usual. The augmented-core Taylor identity cancels the linear term, leaving $q\le B_*-\gamma DK_r+o(T)$, which is (C6)'s upper to the stated accuracy. These two subsequence alternatives cover all ratios. Finally let $\gamma\uparrow1$ in the bound for the limsup of the error divided by $T$; $D K_r/T$ is uniformly bounded.

**Proof of attainment to this order.** Take ranks approaching (C7) to error $o(1)$. Fill all cross holes and follow the optimal full-biclique path. Use those ranks in the smaller side and in the ordinary part of the larger side after activating all exceptions first. For the ordinary mask this moves every nominal rank threshold by $O(r)$, costing $O(r\kappa)$ in its slot integral, so the resulting ordinary-mask loss is $DK_r+o(T)$. The exceptional-endpoint missing crosses are dead by fast radius $r$, losing at most $O(r^3)$. The fill debit relative to full designation is $M^2/2$, $M=ar-P+D$ with $P=o(r)$ the exceptional-to-ordinary original mass. Thus $M^2/2=a^2r^2/2+o(T)$. Move all original internal exceptional pairs ahead of the fills. The loss from the move is at most $P(M+r^2/2)=o(T)$ by the paired-slot construction in the [band proof, §3](TWO_CLASS_RESIDUAL_MODEL.md). This proves (C6).

**Strictness and scale.** If $D/r^2$ stays bounded, the first negative term in (C6) supplies the sign for small enough $r$; the remainder is $o(r^2)$ in that regime. If $D/r^2\to\infty$, then $\kappa/D$ stays bounded and $K_r$ is bounded away from zero. Indeed the ordinary-column projection of any first $y/b$ fraction can carry at most $\kappa y/D$ of the normalized mask. Before fast radius $v=\min(1/4,D/(2\kappa))$ the smaller side is untouched, so at least half of its missing pairs survive the nominal rank test. Thus $K_r\ge v^2/4>0$ uniformly on that subsequence. This proves a strict signed loss on *all* the stated scales. Since $D_*\le D+ar+r^2/2$, a loss of order $r^2+D$ entails a quadratic actual-edit penalty for the class, with local constants depending on the chosen fixed marginal cap bound. The zero-mask case is covered by the first alternative.

For doubly regular masks the union bound gives the universal lower bound $K_r\ge K$ in (C1). Equality at leading order is realized by the cyclic band. A preassigned labeling of an arbitrary mask need not realize its minimizing ranks. A core with highly concentrated omissions violating the marginal cap condition, or a lower construction with original edges from exceptions to both ordinary sides, requires separate analysis.

## Static loss at a finer concentration scale

**PROVED — RESTRICTED CLASS, analytical.** Retain the one-sided exceptional hypotheses and optimal whole-graph aspect. In place of the diffuse cap condition, put
$$
 A_r=D K_r,\qquad T_r=r^2+A_r,\qquad \kappa^2=o(T_r).
$$
Then the full expansion holds with a remainder measured against the *actual leading loss*,
$$
               q(H)=B_*-a^2r^2/2-A_r+o(T_r).                       \tag{C8}
$$
This permits $K_r\downarrow0$ and does not impose $D=O(r^2)$. In particular it covers arbitrary masks if $\kappa=o(r)$ or $\kappa^4=o(D^3)$. The second condition follows from $A_r\ge D\min(1/4,D/(2\kappa))^2/4$ proved above. Since $D\le\kappa$ and $D_*\le D+ar+r^2/2$, (C8) implies a quadratic actual-edit loss. This result concerns a matching value, beyond the more general signed upper for concentrated masks.

We first strengthen the chronological convergence estimate. Use normalized side ranks $z=x/a_c$, $w=y/b_c$, and divide the internal clock by its terminal length, so its parameter $\sigma$ lies in $[0,1]$. Let $V(z)=Y(a_c z)/b_c$ be the row boundary of the realized path. The row boundary on the optimal path at aspect $a_c$ is
$$
 V^*_{a_c}(z)=\big[1+\sqrt{1-4(a_c/b_c)^2G_1(z)}\big]/2 .
$$
The discriminant is uniformly positive near $a$, so $\|V^*_{a_c}-V^*_a\|_\infty=O(r)$. The squared row bound in PR #8 gives $\int|V-V^*_a|dz=O(\sqrt I+r)$. The same $L^1$ discrepancy holds for the column boundaries by integrating the area of the symmetric difference of the subgraphs. This avoids any pointwise continuity requirement for the inverse row map at its plateau. For a given $A$ rank $z$, the normalized chronological arrival is, almost everywhere in $z$,
$$
 \sigma_A(z)=\frac{a_c^2z^2+b_c^2V(z)^2}{a_c^2+b_c^2}.
$$
Thus its $L^1(dz)$ discrepancy from the whole-graph optimal arrival at aspect $a$ is $O(\sqrt I+r)$; the same reasoning with the column boundaries applies to $B$. One more layer-cake identity now bounds the sum of the two chronological $L^1(d\sigma)$ discrepancies of the normalized rank functions by $O(\sqrt I+r)$. Monotonicity is the only inversion hypothesis in these layer-cake identities. [Row inversion and support bounds](../second-order-rigidity/CORE_ORDER_STABILITY.md)

Write $R$ for the ordinary path, support and inactive-rectangle loss in the root-clock comparison; it includes both $I$ and all uncredited inactive mass. The integrated true support excesses are $O(\sqrt R)$ there. Rank the ordinary vertices by their actual first activations. A change of normalized threshold by $v$ on either side changes the unnormalized mask weight by at most $C\kappa v$. Clock length and normalization differ by $O(r)$, at cost $O(rD)$. In whole-graph units the static mass lost in true inactive rectangles is therefore at least
$$
                       A_r-O(\kappa\sqrt R+r\kappa+rD).
$$
For an exact translation, the core-unit static integral uses vertex masses scaled by $1/(1-r)$ twice and a core internal clock scaled the same way twice; multiplication by $(1-r)^4$ gives the whole-graph integral. Comparing normalized clocks of slightly different side proportions accounts for the stated $O(rD)$ term.

For the lower bound pick ranks in (C7) within $o(T_r/D)$ of its infimum when $D>0$. The previous attaining schedule loses $A_r+O(r\kappa)+o(T_r)$ on the ordinary mask. The remaining expansion is unchanged: $D=O(\kappa)=o(\sqrt{T_r})$, $r\le\sqrt{T_r}$, the exceptional original mass is $o(r)$, and hence the fill cost and the exceptional pair moves have the required error $o(T_r)$.

For the upper it suffices to consider orders within $O(T_r)$ of $B_*$. Use core units in applying (2)–(4) of the [root-clock comparison](ROOT_CLOCK_PERTURBATION.md), and write $\delta'=F(a_c)-D^2/[2(1-r)^4]-P_0$. Its inequalities give $\delta'\ge R-O(\kappa\sqrt R+\kappa^2)$ and $J\le J_f(Y_*)+O(\sqrt R)+o(\sqrt R+\kappa)$. Bounding the two-root coefficient absolutely and expanding the complete reference through first order therefore gives
$$
             R\le O(T_r)+O((r+\kappa)\sqrt R)+O(\kappa^2+r\kappa).
$$
Here all core/whole normalizing factors are uniformly bounded and $D^2=o(T_r)$. The inequality implies $R=O(T_r)$. In the core deficit receipt the error $O(\kappa\sqrt R+\kappa^2)$ is consequently $o(T_r)$. The receipt retains $I$ and the entire static integral simultaneously since both occur in the definition of $R$. The root rewards have excess over $J_f(Y)$ at most $o(\sqrt R+\kappa)$, which costs $o(T_r)$ after multiplication by $r/(1-r)$. Pay positive radial gain by completing the sharp square in $I$, retaining the static mass in full. If $r^2=o(T_r)$ the bounded direct two-root term is already $o(T_r)$. On every subsequence where $T_r=O(r^2)$, the near-benchmark lower and the first-order upper force the mean root onto the maximizing face, and the direct coefficient and Taylor identity used in (C1) give the additional $-a^2r^2/2$. These two alternatives, after passing to subsequences, prove (C8).
