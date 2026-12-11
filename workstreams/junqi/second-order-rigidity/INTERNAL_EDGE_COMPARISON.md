# Comparing internal originals without discarding their witnesses

## A finite signed identity

**PROVED — ANALYTICAL.** Fix any cut of a triangle-free designated prefix on $n$ vertices. Let $C$ comprise its crossing originals and $I$ its internal originals, with counts $c,i$. Fix an arbitrary ordering $\pi$ through the prefix. Compare with the order on prefix $C$ that replays the same suffix, then appends the $i$ former internal originals in any order. Write $m=\binom n2-c-i$ for the number of replayed suffix slots. Give an original edge rank zero, each replayed suffix event its rank from $1$ to $m$, and each deferred pair rank $m+1$ when testing survival through that replay. For each $w\in C$ let $d_0(w)\in[1,m+1]$ be its first-triangle index in the replay, clipped to $m+1$. Let
$$
 b_I(w)=\min\bigl(\{r(g): f\in I,\ \{w,f,g\}\text{ form the edges of a triangle}\}\cup\{m+1\}\bigr).
$$
Here $g$ is crossing, and every such $g$ belongs to the original suffix by triangle-freeness. For $f\in I$ let $d(f)$ be its first-triangle rank in the actual suffix, clipped to $m+1$. Write $A_\text{end}$ for the total retained-original credit over the $i$ appended slots. The exact difference of the two scores is
$$
 Q(\pi)-Q(\pi')=ci+\frac{i(i+1)}2+\sum_{f\in I}(d(f)-1)
       -\sum_{w\in C}(d_0(w)-b_I(w))_+-A_\text{end}.                 \tag{I}
$$
The two triangular prefix areas give the first two terms. At a replayed slot, a triangle on a crossing edge using a deferred original has one such internal pair and one additional crossing pair. The latter's rank is its triangle time. The old death rank for $w$ is therefore $\min(d_0(w),b_I(w))$. Its first lost slot is included, its death slot in the replay excluded, giving the signed term in (I). Each internal original survives exactly $d(f)-1$ replayed slots. The appended slots count only for $\pi'$. These counts prove the identity, including simultaneous deaths. Taking a minimum before summation avoids charging an original killed by several witnesses several times. This formula applies to arbitrary reassignments by using the proposed cut and recomputing its two original sets.

There is a load bound on the positive internal term. At any replayed time put $M$ equal to the current **number** of missing cross pairs. Every surviving $A$-internal original $uv$ requires, for every vertex $z$ on $B$, at least one of $uz,vz$ still missing. If $\Delta_A$ is the maximum original internal degree on $A$, the number of surviving such originals is at most $\Delta_A M/|B|$; the double count assigns at most $\Delta_A$ incidences to one missing pair. The transposed bound gives $\Delta_B M/|A|$. Thus when both parts are nonempty the sum of the positive lifetimes in (I) is bounded by
$$
 (\Delta_A/|B|+\Delta_B/|A|)\sum_{g\text{ cross fill}}(r(g)-1).
$$
This converts the internal benefit into a cost depending on *when* the opposing missing pairs were filled. The negative witness term in (I) remains available. Neither term alone has a universal sign after optimizing. A late fill can keep an internal original alive for a long time.

## A signed upper allowing internal edges of the defect scale

**PROVED — RESTRICTED CLASS.** Take an optimal unit complete core of proportions $a=\alpha_*$, $b=1-a$, and add mass $t$ of arbitrary triangle-free exceptions whose core neighbors all lie on $A$ and whose degrees are at most $a-\rho$, with fixed $\rho>0$. Allow any admissible exceptional-to-exceptional originals. Put $m=a-\bar d\ge\rho$. In core units the optimized upper is
$$
 V(t)\le (1+t)^4F(a/(1+t))-t^2m^2/2+o(t^2).
$$
This is a fixed-profile result, with the upper for varying profiles also obtained along subsequences on which the marked laws converge and the degree margin holds. To verify the latter assertion, pass to a limit on the core- and first-order-maximizing face. Its mean degree is the limit of the prior means by convergence of star moments. The upper on the direct two-exception coefficient allows all exceptional internal originals. The uniform square-root estimate for the core loss bounds the change of the other two coefficients via completing the square. [Sharp first-order response to core deficit](CORE_CHRONOLOGY_STABILITY.md) · [Direct face calculation](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

Whole-graph normalization divides by $(1+t)^4$. On the extension placing all exceptions on $B$, the cross deficit is $tm/(1+t)^2$, while the internal original density is at most $t^2/[2(1+t)^2]$. Changing this proposed cut to the prescribed optimal size costs at most $|a/(1+t)-\alpha_*|+O(1/n)$. The upper has a signed loss of order $t^2$ even when the internal original density itself has this order. For fixed $\rho$ it yields a positive quadratic coefficient in actual edit: use $D_{\alpha_*}\le(2+a)t$ for small $t$ in the limit and $B_*-q\ge\rho^2 t^2/4$ for sufficiently small $t$. The radius is ineffective. One example admitting positive internal original density joins two equal-mass exceptional types with disjoint original neighborhoods in $A$. Their union with the core is triangle-free. The upper applies regardless of when those internal originals kill other pairs.

Finally, a triangle-free prefix whose cross omissions all lie in the narrow patch of (T) is automatically bipartite on that cut. Any two vertices on one side miss fewer than the size of the opposite side between them and hence share an original opposite neighbor. This rules out every possible internal original under those hypotheses. Arbitrary internal edges together with concentrated omissions outside these classes are recorded in the regime ledger. [Patch theorem](UNIFORM_LOCAL_RIGIDITY.md)

The finite identity was checked on all 20,160 order, prefix and nontrivial unordered cut triples on four vertices. The program recomputes both live trajectories and separately uses the missing-edge ranks to predict the signed difference. [Verifier](verify_internal.py) · [Replay](internal_replay.log)
