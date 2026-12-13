# J1 · A linear-size exceptional set is compulsory at a genuine maximizer

Consider asymptotic designated-original lifetime scores $q$ of triangle-free prefixes and arbitrary legal completions. Write $C_*$ for the unrestricted supremum, $a=\alpha_*\in(.432,.433)$, $b=1-a$, $B_*<.043728$ for the complete-biclique benchmark, and $s=D_*$ for actual edit distance to a complete bipartite graph of split $a,b$. Pairs are unordered and all masses are in whole-population units. Randomly choosing a prescribed split gives $s\le ab+h(1-4ab)\le1/4$ by Mantel. As throughout J1, statements concern limits, not a vanishing finite-size scale.

**Theorem.** Suppose $s>0$ and $q\ge C_*-10^{-5}s^2$. On **every** prescribed split:

* To leave a core in which every vertex misses at most 2% of its retained opposite side, one must delete **more than $5s/8$** of the vertices.
* In particular at least $5s/8$ of the vertices miss more than **1.25%** of their opposite side before deletion (strict inequality in the mass for limiting deterministic sets). If $5s/8\le.02$ the threshold can be raised to **1.9%**.
* On an optimal split this is a linear-scale phenomenon: those missing more than 1.25% have mass at most $2s/(.0125a)$. Their incident missing edges have mass at least $.0125a(5s/8)/2>.00168s$.

This gives a uniform necessary concentration scale without fixing the number, placement, or neighborhoods of the exceptions. The hypothesis involves $C_*$, not merely $B_*$. No equality of the two optima is assumed. An unconditional competitor test for individual near-benchmark orders is given below.

## The deletion inequality

Let $E$ have mass $e$, $c=1-e$, and let $c_j$ be the mass of successful disjoint comparisons having $j$ endpoints in $E$, so $q=\sum c_j$. Reweight the vertices of $E$ by $1+\lambda$, leaving all others unchanged before normalizing. For any $\lambda>0$ the same chronological order produces a competitor of score at least
$$
 \frac{\sum_{j=0}^4(1+\lambda)^j c_j}{(1+\lambda e)^4}.
$$
For rational weights replace vertices with proportional independent clones; play each pair block consecutively, appending edges within clone classes last. An earlier witness would project to an earlier witness in the original order. Disjoint credits lift; repeated-label effects vanish in the limit. Continuity gives the general inequality. If credits were shortened, use actual survival throughout; this only improves a supplied lower bound.

Assume the retained core has the stated caps on a cut, not necessarily inherited from a prescribed split. It is bipartite by common original neighbors. Let $p$ be its smaller relative side, $\delta$ its missing cross mass in whole units, $R$ the mass of **all originals touching $E$**, and $x=|p-a|$. Projecting away $E$ can only extend lifetimes. Thus by the two-sided 2% cap theorem
$$
 c_0\le c^4 B_*-\delta^2/2-H,\qquad
 H=\begin{cases}c^4x^2/5 & p\ge .42,\\0 & p<.42.\end{cases}
$$
Here the first line also uses split curvature. With $w_j=((1+\lambda)^j-1-\lambda)/\lambda$ one has
$\sum_{j\ge2} w_j c_j\ge(1+\lambda)R^2/2$:
every pair of distinct originals touching $E$ earns a prefix comparison, and disjoint pairs have at least two exceptional endpoints. This deals also with originals inside $E$; it is not valid to replace the prefix by arbitrary non-original contacts.

Put $\epsilon=C_*-q$. Subtracting the retained upper from the competitor test gives
$$
 c^4(C_*-B_*)+H+\delta^2/2+\sum_{j\ge2} w_j c_j
 \le C_*\,T_\lambda(e)+(1+1/\lambda)\epsilon,
$$
$$
 T_\lambda(e)=(6+6\lambda)e^2+4(\lambda^2-1)e^3+(1+\lambda^3)e^4.
$$
Indeed the numerator of the competitor is $(1+\lambda)q-\lambda c_0+\lambda\sum_{j\ge2}w_jc_j$. For $\lambda=.01$ and $e\le.16$, $T_\lambda(e)\le 6.06e^2<c^4$, so $C_*\ge B_*$ gives
$$
 H+\delta^2/2+1.01R^2/2\le 6.06 B_* e^2+101\epsilon. \tag{1}
$$
At exact attainment one may instead take $\lambda\downarrow0$ in the preceding inequality with weights $j-1$ and polynomial $6e^2-4e^3+e^4$.

## Prescribed cuts and the concentration threshold

If $e\le k s$ with $k=5/8$, then $e\le5/32<.16$. Comparison with the prescribed split costs at most $\delta+be+R$, since the target cross pairs touching $E$ have mass at most $be$. Thus (1) and Cauchy imply
$$
 1\le .568 k+\sqrt{(2+2/1.01)(6.06\cdot .043728 k^2+.00101)}<1,
$$
a contradiction. The margin here is small; the included checker uses rational arithmetic. More explicitly, with $s>0$ the same comparison in the original competitor test shows that if $e\le k s$ and $q\ge B_*-10^{-5}s^2$, then reweighting $E$ by 1.01 **strictly beats $q$**. Indeed the numerator minus $(1+\lambda e)^4q$ is at least
$$
 \lambda\left[ (c^4-T_\lambda(e))(q-B_*)+\delta^2/2+1.01R^2/2-B_*T_\lambda(e)\right]
$$
and the bracket is $>.001s^2$ by the same rational inequality with $.00101$ replaced by $.001+10^{-5}$. This is a score improvement, not an absolute exclusion below $B_*$.

Delete the vertices missing more than .0125 of their opposite side. If $e\le ks$, the remaining relative omissions are at most $.0125(.432)/(.432-5/32)<.02$, impossible by the preceding result. For $ks\le .02$ use $.019(.432)/(.432-.02)<.02$ instead. The other assertions follow by double counting. In finite sequences apply thresholds before taking subsequential limits, so no continuity of threshold statistics is required.

## Unaligned cores and the degree detector

Even allowing a new split on the retained vertices, any such 2%-core with $p\ge.42$ requires $e>.55s$. If $e\le.02$ it requires $e>5s/8$. Indeed if $a\in[cp,cp+e]$, extend the core split to the target and use the prescribed case. Otherwise put all deleted vertices on the side making the split closest to the target. The remaining mismatch is $w=cx-me>0$, where $m=a$ if $cp>a$, and $m=b$ if $cp+e<a$. Target pairs touching $E$ before correcting the split have mass $ce(m+x)$, since all of $E$ is placed on one side. Correcting it costs $w(1-w)$. Thus
$$
 s\le\delta+R+ce(m+x)+w(1-w)\le \delta+R+(1-e^2)x.
$$
For $e\le k s$, (1) implies
$$
 1\le \sqrt{\left[5(1+e)^2/(1-e)^2+2+2/1.01\right]
 \left[.043728\, k^2(6.06-3.9996 e+1.000001e^2)+.00101\right]}.
$$
The right side is strictly below one for $k=.55$, $0\le e\le .1375$, or $k=5/8$, $0\le e\le .02$, by the rational slab tests below.

For the eighth-degree statistic $L$ of J1 DEGREE_DETECTOR.md, the same bad set there satisfies $e\le110000 L$, and for $e<.0025$ its complement is such a 2%-core with $p\ge.42$. Thus
$$
 L\ge \min(.0025,5s/8)/110000 \ \ge s/11{,}000{,}000.
$$
This strengthens the former quadratic detection scale to a linear one **for near-$C_*$ orders**; the old bound for near-$B_*$ orders has a different hypothesis. The upper $L=O(s)$ in the earlier detector note still applies.

## Inputs and replay

The score inputs are J1 MAX_HOLE_2_PERCENT.md, the prior degree-detector note for the final corollary only, and [split curvature at 7c808e7](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7/workstreams/junqi/effective-local-radius/SPLIT_CURVATURE.md). The cloning comparison is direct. Run `python3 verify_linear_core.py` for the rational numerical checks, not a formal verification of the external analytical inputs.

