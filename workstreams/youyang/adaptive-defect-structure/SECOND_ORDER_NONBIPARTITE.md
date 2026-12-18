# LXXIV — second-order loss of nonbipartite exceptional structure

**Setting and conventions.** We follow PR #7 (`junqi/exceptional-vertex-rigidity`, [SECOND_ORDER_ENVELOPE.md] and [EXCEPTIONAL_PROFILE_OPTIMIZATION.md]):

- the core is $K_{A,B}$ at the optimal split $a=\alpha_*$, $b=1-a$, $h=ab$;
- a typed root population has mass $t$ in core units, and $V(t)=B_*+4B_*t+c_2t^2+o(t^2)$;
- whole-graph units are $q=(1+t)^{-4}V(t)=B_*+(c_2-6B_*)t^2+o(t^2)$;
- so **a strict second-order loss relative to the optimal biclique** means $c_2<6B_*$.

The upper coefficient is
$$\bar c_2=\max_{\mathcal A}[P_2+K]\qquad\text{(formula (S) of PR \#7)},$$
where:

- $\mathcal A$ is the joint face $P_0=B_*$, $J=4B_*$;
- $P_2$ is the direct two-root coefficient;
- $K\ge0$ is the gain from moving the core order off the face.

**Notation for the root structure.**

- $R$ is the support graph of the root–root originals (the edges of $H[E]$), and $G$ is their mass.
- A root is **partial** if all its core neighbours lie on $A$ and its degree satisfies $0\le d_z<a$; empty roots are included.
- At the optimal biclique, partial roots are placed on the $B$ side. So every edge of $R$ between partial roots is a **same-side** original. By LXXIII-C1, every odd cycle of $R$ contains such an edge.

**Status labels:**

- E, F and C (on the face) are **PROVED**;
- the off-face statement is **PROVED as an inequality**, and becomes a strict loss **CONDITIONAL** on PR #7's open $K$ bound;
- there is one **negative** finding: odd cycles of empty roots cost nothing extra.

## Theorem E (embedding identity; PROVED, finite and exact)

Let $H$ be triangle-free, let $G\subseteq H$ be any set of originals with $|G|=g$, and let $\pi$ be any suffix order. Let $\iota\pi$ be the order on prefix $H-G$ that inserts $G$ first and then $\pi$. Then
$$
Q_H(\pi)=Q_{H-G}(\iota\pi)+\binom{g+1}2+\sum_{f\in\pi}\#\{\text{$G$-originals alive after }f\}.
$$

*Proof.*

- Inserting $G$ creates no triangle, so from that point on both runs have identical states.
- The prefix square splits as $\binom{h+1}2=\binom{h-g+1}2+g(h-g)+\binom{g+1}2$, and the $g(h-g)$ part is exactly what the $G$-events credit in $\iota\pi$.
- Every later live count differs by exactly the alive $G$-originals. ∎

Exact on 3,000 random triples $(H,G,\pi)$.

**Consequence.** $Q^*(H)\le Q^*(H-G)+\binom{g+1}2+\max_\pi(\text{suffix lifetime of }G)$. Deleting originals loses at most their own suffix lifetime.

## Theorem F (fill–kill game; PROVED)

On $\mathcal A$, every partial root makes all its $A$ contacts ("fills") by core coordinate $0$ (PR #7 §5). The second-order credits of root–core originals on other roots' fills form a scheduling game:

- An original $(z',w)$, with $w\in N(z')\subseteq A$, dies at the **first fill $(z,w)$ by an $R$-neighbour $z\sim z'$**. That fill closes the triangle $zz'w$.
- Fills only kill originals in their own column $w$.
- The owners of a column form an independent set of $R$, because adjacent roots have disjoint neighbourhoods (LXXIII-A).
- When $R=\varnothing$ the fill credit is $D(a-D)$, where $D=\int d_z$. With $R$, it is $D(a-D)-\Lambda$, where $\Lambda$ is the fill-event mass after deaths, integrated over the originals.

**Lower bound.** Set
$$
\kappa(R)=\min_{U}\frac{\nu(N_R(U))}{\nu(U)},
$$
where $U$ runs over nonempty sets of non-isolated owners of a column. Let $D'$ be the original mass of non-isolated roots. Then **every** fill order has
$$
\Lambda\ \ge\ \tfrac12\,\kappa(R)\,D'^2 .
$$

*Proof.*

- At any time $\tau$, let $U_w(\tau)$ be the alive owners of column $w$. All their killers' fills in column $w$ lie after $\tau$. So the fill mass after $\tau$ is at least $\sum_w\nu(N(U_w))\ge\kappa\cdot\mathrm{live}(\tau)$.
- Integrate over death times: $\int\mathrm{live}(\tau_x^-)\,dx\ge D'^2/2$.
- The discrete analogue is $\Lambda\ge\kappa D'(D'+1)/2$. It is checked against the exact subset-DP minimum over **all** orders on 250 random instances, 84 of them tight. ∎

With a graphon support, killing in a column is still effectively instantaneous at the first positive killer mass, so only the support graph $R$ matters.

**Exact value for uniform odd cycles.** Take $R=C_{2k+1}$ with equal class masses. Then:

- $\kappa=(k+1)/k$, since an independent $U$ of size $j\le k$ has $|N(U)|\ge j+1$.
- The bound is attained when every column is owned by a maximum independent set: all columns then have the same ratio, and any column order is Smith-optimal.
- For $C_5$ with singleton-owned mass $X_1$ and pair-owned mass $X_2$, Smith's rule (singletons first) gives exactly $\Lambda=(X_1^2+3X_1X_2+3X_2^2)/25$.

## Theorem C (face coefficient; PROVED)

**Setting.** Every root is partial, and $R$ is arbitrary (triangle-free, with disjoint neighbourhoods on its edges).

**Credit accounting on $\mathcal A$:**

- $R$-originals earn $h$ each as prefix insertions, exactly what they would earn as early events. So the $h/2$ term is unchanged.
- $R$-originals earn zero at core events: both endpoints see all of $A$ after coordinate $0$, so they have common witnesses.
- All other terms with an $R$-original are $O(t^3)$.
- The partial roots' $B$-contact term (ii) is $0$, as in PR #7 §6.

Together with Theorem F this gives
$$
P_2\ \le\ \frac a2-\frac{(a-D)^2}2-\Lambda^*_R ,\qquad
\Lambda^*_R\ \ge\ \tfrac12\kappa(R)D'^2 ,
$$
with equality for the face-restricted optimum, using the attaining schedule of PR #7 §6 with the fills ordered optimally.

**Uniform odd cycles** (rational enclosure in `second_order_nonbipartite.py`): the maximum face coefficient is
$$
c_2^{\rm face}(C_{2k+1})=\frac a2-\frac{(k+1)a^2}{2(2k+1)},
$$
attained at $D=ka/(2k+1)$.

| $R$ | face max $P_2$ | whole-graph face loss $6B_*-P_2$ |
|---|---|---|
| independent (PR #7) | $a/2=0.216292\ldots$ | $\ge0.0460717$ |
| $C_5$ | $a/2-3a^2/10=0.1601533\ldots$ | $\ge0.1022104$ |
| $C_7$ | $0.1628266\ldots$ | $\ge0.0995371$ |
| $C_{2k+1}$, $k\to\infty$ | $\to a/2-a^2/4$ | $\ge0.0930867$ |

**Conclusion.**

- On the maximizing core face, every same-side root–root structure carrying originals is a **strict additional second-order loss** relative to the biclique, of at least $\kappa D'^2/2$. For uniform odd cycles this extra loss is at least $a^2/4$.
- **Negative finding:** an odd cycle consisting of **empty** roots has $D'=0$ and costs nothing beyond the independent empty-root loss. Non-bipartiteness alone does not create the loss; the loss comes from root–core originals killed by neighbouring fills. This agrees with LXXIII-C3.

## Off-face: the $K$ term

Apply Theorem E with $G=R$-originals, in the continuum.

- $\iota$ maps $\mathcal A_R$ into $\mathcal A_\varnothing$, preserving $P_0$ and $J$, because those are one-root quantities.
- It is continuous, so $K_R(p)\le K_\varnothing(\iota p)$.
- $P_2^R(p)=P_2^\varnothing(\iota p)$ on $\mathcal A_R$, because the $R$-suffix lifetime is $0$ there.

Therefore:

- **PROVED:** $\bar c_2(R)\le\bar c_2(\varnothing)$. Root–root originals never raise the second-order envelope.
- **PROVED:**
$$\bar c_2(R)\ \le\ \frac a2-\frac{(a-D)^2}2-\Lambda^*_R+\sup_{\mathcal A_\varnothing}K_\varnothing .$$
- **CONDITIONAL:** a strict whole-graph second-order loss $q\le B_*-\delta t^2$ follows whenever
$$\sup K_\varnothing<6B_*-\tfrac a2+\tfrac{(a-D)^2}{2}+\Lambda^*_R .$$
The threshold is larger than the independent profile's threshold by $\Lambda^*_R\ge\kappa D'^2/2$; for uniform $C_5$ at the optimum $D$ it is $0.1022$ instead of $0.0461$.
- **OPEN:** bounding $K_\varnothing$. PR #7 shows $\sup K\ge6B_*+a^2F''(a)/2-a/2>1/500$ for a single partial $A$ type; no upper bound is known.

**Other root types.**

- Profiles with positive mass of partial-$B$ roots lose at **first order**, whatever $R$ is ($\lambda(B,d)>0$, PR #7).
- Edges between a $B$-side root and an $A$-side clone are cross edges of the comparison biclique. They die at the $B$ activations, as core cross edges do, so they cost nothing.
- Perfect clones ($d=a$) with delayed clocks are excluded from Theorem C.

## Files

`second_order_nonbipartite.py` checks Theorem E, the discrete form of F, and the rational constants of Theorem C; its log is `second_order_nonbipartite.log`.
