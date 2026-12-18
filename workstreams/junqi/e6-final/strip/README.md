# A uniform loss on the small positive-defect strip

Let $q$ be the designated-original lifetime score of any triangle-free prefix and any admissible chronology in the [marked limit model](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md). Use vertex mass one and unordered pair and triple units. Write $\sigma$ for the mass of triples inducing exactly one original edge, $F$ for the [complete-bipartite optimum](../../BIPARTITE_OPTIMUM.md), and $B_*=F(\alpha_*)$. No optimality of the law, choice of suffix, fixed exceptional type profile or prescribed cut is assumed.

**Theorem.** The following two estimates hold, including their upper endpoints.
$$
\begin{aligned}
0<\sigma\le 2\cdot10^{-3703}&\implies
 q\le B_*- .49999999999959\,\sigma^2,\\
0<\sigma\le 10^{-3412}&\implies
 q\le B_*- .0039\,\sigma^2.
\end{aligned}                                                        \tag{1}
$$
In particular let $Q_{\rm strip}$ be the supremum with $10^{-3704}\le\sigma\le10^{-3412}$. Then
$$
 B_*-(1/2+10^{-1233})10^{-7408}
 < Q_{\rm strip}\le B_*-\frac{49999999999959}{10^{7422}}.           \tag{2}
$$
The loss is relative to the actual real number $B_*$. For any finite labelled order on $n\ge3$ vertices with $h_n$ original edges and $\sigma$ calculated in units $1/n^3$, the upper for $Q/n^4$ adds $h_n/(6n^4)$.

We use the projection and signed estimates from [LXXIII-D, §§2–3 at aec5e01](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/local-proof.md), called **D** below. Its published final radius $10^{-4039}$ is for prescribed-size edit. Here the initial cut is free to have a different aspect. The ordinary error controls the projection scale, while the initial aspect enters through a separate bound on $|F'|$. Crucially, **the comparison to $\sigma$ uses the resulting cut before changing its size**. The [exact scalar replay](verify.py) checks the new parameter ranges. These computations depend on the cited analytical estimates.

## 1. A cut and a performance test

The edit mass to **any** complete bipartite cut is at least $\sigma$. Indeed the target has no one-edge triples and each changed pair can affect at most one unit of third vertices. There is also a cut of edit $s_0\le3\sigma$. The neighborhood of a random vertex as one side disagrees precisely on the pairs forming one-edge triples with it, by triangle-freeness. Averaging gives $3\sigma$. For a conditional kernel, fix the center and refine each other vertex by an independent uniform coordinate to realize its adjacency to the center, retaining the original kernel between refined types. The same expectation holds and this refinement preserves the original marked law. See also the [neighborhood-cut identities](../../second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md).

Assume $q\ge B_*-\sigma^2/2$, which suffices for both claims. If $p$ is the smaller side mass of this cut, the [linear comparison, (1)](../../e6-joint/LINEAR.md) and [global curvature](../../effective-local-radius/SPLIT_CURVATURE.md) give
$$
 \tfrac15(p-\alpha_*)^2\le(79/6)s_0+\sigma^2/2,\qquad
 |p-\alpha_*|<15\sqrt{\sigma}.                                    \tag{3}
$$
For each row we use the following upper scales. Put $H=L^{24}$ and $E=L^2=H^{1/12}$.

| Upper $\sigma$ | $L$ | Loss coefficient |
|---|---|---|
| $2\cdot10^{-3703}$ | $10^{-152}$ | $.49999999999959$ |
| $10^{-3412}$ | $(31/25)10^{-140}$ | $.0039$ |

Use $\tau=10^{-54}$ and $\rho=\tau/2$. Apply the [marking and absorption construction, (1)–(4)](../../effective-local-radius/EFFECTIVE_EDIT.md) to this cut. Its use of the initial aspect in constructing the core only requires that both unmarked parts have mass above $.4$. This follows from (3), since the marked mass is at most $2s_0/\tau<\tau/8$. With $r$ the unreabsorbed mass and $w$ the mass switched on reabsorption, $\tau r+.4w\le s_0$. Put $U=1-r\ge15/16$ and $t=r/U$. In core units write $a$ for the side inherited from the smaller part, $b=1-a$, and $D$ for missing cross area. Then
$$
 D\le4s_0,\qquad t\le16s_0/(15\tau)\le\tau/15,\qquad
 |a-\alpha_*|\le|p-\alpha_*|+2r+w<E.
$$
The smaller core side in whole units is $p_0=Ua$ with $|p_0-p|\le r+w$. Both $a,p_0$ belong to $[.432,.433]$, giving $|F'(a)|\le E$ by stationarity of the restricted optimum and $|F''|<.4887$ there. Each ordinary missing degree is at most $(\tau+2s_0/\tau)/U<2\tau$, and each remaining root misses at least $\tau$ on **each** ordinary side.

For root degrees $d_A,d_B$ in core units, average over the conditional root probability law $\nu$. Write $m=a-\mathbb E_\nu d_A\ge\tau$ and $N=D+tm$. When $t=0$, use $m=a$. Assigning every root to the larger side gives the preliminary comparison
$$
 \sigma\le\frac{N+t\mathbb E_\nu d_B+t^2/2}{(1+t)^2}
       \le \frac{5N}{2(1+t)^2}.                                   \tag{4}
$$
Indeed $a d_B\le D+b(a-d_A)$ by the missing neighborhood rectangle, and $1+t/a,1+b/a+t/(2m)\le5/2$. Write $V=(1+t)^4 q$ and $G=(1+t)^4F(p_0)$. By (4), $V\ge G-25N^2/8\ge G-8N^2$, the test of D §1.

## 2. Parameter checks for the chronological estimates

Sort the ordinary originals first, retaining the suffix. Conservative original deaths before the end of the triangle-free prefix can first be moved to that endpoint, which only increases credit. Use the [four-endpoint expansion and ordinary receipt, (3)–(5)](../../effective-local-radius/EFFECTIVE_SIGNED_SQUARE.md). For the four-core score $P_0$, let $R=F(a)-D^2/2-P_0$. Then
$$
 0\le R\le t/2+3t^2/4+t^3/3+3t^4/32+8N^2,\quad
 D+R\le H,\quad t,N\le2H.                                         \tag{5}
$$
The last two tests use $D\le12\sigma$, $t\le16\sigma/(5\tau)$ and $N\le D+t$. The [ordinary maximum-degree theorem](../../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md) applies to the caps above, giving $R\ge0$ even when root witnesses are present. For $t=0$ this and $\sigma\le D$ already prove (1).

Here are the inputs for the remaining estimates, recorded to distinguish the uses of the scales $H,E$ and $t$. All inequalities in this section use both rows of the table independently.

* **Ordinary receipt.** The inversion integral $I\le R+\sqrt D<10^{-8}$ supplies the early and late corridor. The late-fill lower debit $(a-4\tau).49$ exceeds $.20$. Thus $I\le2R$, the fill-radius integral is at most $250R$, the early smaller-side radius $x_0\le10^6 R<\tau/2$, and $I_++Z\le R$ for the positive-row inversion $I_+$ and the normalized averaged witness charge $Z$ on any subset of roots. This uses the [shared witness accounting](../../effective-local-radius/SHARED_WITNESSES.md).
* **Projection.** D §2 applies with $D+R\le H$ at the same ordinary aspect and clock. Its [underlying projection](../../effective-local-radius/EFFECTIVE_ROOT_CLOCK.md) uses heavy threshold $H^{2/3}$ and displacement $K_0=4H^{1/6}=4E^2$. The improved estimate of D uses $448^{1/4}<6$ and $K_0<E$ for the two advances, and $2216^{1/4}<7$ for the heavy live-original contribution. The replay checks the sum of its contact, fill, demotion and activation allowances against $100E$. Thus the loss per projected root is at most $100E$, and cumulative contact and degree errors are at most $20E$. No bound $|a-\alpha_*|\le H$ is used here.
* **Good roots.** Write $J_0=4F(a)-aF'(a)$ and call a root good when its actual one-root coefficient $J_z\ge J_0-E$. Let $\beta$ be the bad probability. The [ideal-star tolerance](../../effective-local-radius/IDEAL_ROOT_MODULUS.md) is at most $\epsilon=102E<10^{-9}\rho^3$, using $|F'(a)|\le E$. Use D §3 with $\delta=10^9E$, $p_1=10^4\delta$, $v_0=10^{31}L$. In particular $100\epsilon+20E$, $2020\epsilon+20E+K_0$, and $1640\epsilon/.05+20E$ are less than $\delta$. These give the good-root degree on $B$, the positive lead on $B$, and the deficiency on $A$ at actual $y\ge.1$, respectively. The pure-$B$ lag is at most $\sqrt{7020\epsilon/\rho}<v_0/8$ in ideal units. This ensures $C_B\ge.05$ at actual $y=.1$ and thereafter. At the common internal time $v_0^2/2$, $2020\epsilon+20E+K_0<v_0/8$ and $1640\epsilon/v_0+20E<v_0$ give the required $v_0/2\le C_B\le3v_0/2$ and $a-C_A\le v_0$.
* **Signed estimates.** In the [one-root comparison, §§2–3](../../effective-local-radius/EFFECTIVE_ONE_ROOT_RECEIPT.md), the low-$A$ contact region and the region $C_B<(\tau/2)y$ both lie before $y=.1$, as in D §3. There $u,v>.4$ and $x\le x_0$. The signed payments use $.1p_1a>\delta$, $(1-\tau/2)(a-x_0)\ge a-\tau$, and $10^{12}R<1$. The favorable-square and terminal tests use $2\delta/p_1=.0002$ and $K_0<.0001$. For bad roots $D<E/2$ leaves the spare $\beta E/2$ in the averaged one-root bound. At the common time the [two-root estimate, (3)](../../effective-local-radius/EFFECTIVE_TWO_ROOT.md) has error at most $3v_0+2\beta+2D/v_0+v_0^2/4\le4v_0+2\beta$. It allows arbitrary original edges among exceptions.

## 3. Preserving the square in the defect

Use the signed estimate of D §3 before its final numerical simplification. The two one-root radicals use the shared constraint $I_++Z\le R$. With $C_R=10^7/\tau$ and $C_Rt\le1/2$, optimizing the single copy of $-R$ leaves the excess over the canonical quadratic reoptimization term bounded by $t^2(C_Rt+5\cdot10^{11}\delta)$. The signed terms $-D^2/2-tmD-t^2m^2/2$ combine to $-N^2/2$. Including the two-root and higher terms gives
$$
 V\le G-BN^2+2\beta t^2-\beta tE/2,\qquad
 B=\tfrac12-\left[\frac{5p_1+10\delta}{\tau}
     +\frac{4v_0+5\cdot10^{11}\delta+C_Rt+t/3+3t^2/32}{\tau^2}\right].
$$
Here we use $t\le N/\tau$ and $D\le N$. The second row permits $t>H$, so the replay substitutes the actual upper $16\sigma_{\max}/(5\tau)$ for $t$ in this bracket. It checks $0<B\le1/2$ in the sense that $B$ is positive even at those upper endpoints. Since $2t\le E/4$ and $N+t/2\le E/4$, the remaining bad-root debit covers $B[(N+b\beta t)^2-N^2]$. Thus with $W=(N+b\beta t)/(1+t)^2$,
$$
                      q\le F(p_0)-B W^2.
$$
The cut used in (4) has $\mathbb E d_B\le\delta+b\beta$. Hence
$$
 \sigma\le W+\frac{t\delta+t^2/2}{(1+t)^2}
         \le C W,\qquad C=1+10^{64}E,
$$
where $(\delta+t/2)/\tau\le C-1$. The replay checks $B>cC^2$ for the tabulated coefficient $c$. This proves (1). At the transition $.0039(2\cdot10^{-3703})^2>.49999999999959\cdot10^{-7408}$, giving the upper in (2). For finite orders, the [finite lift of D](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/finite-transfer.md) preserves $\sigma$ because repeated prefix types never give a one-edge triple. Its post-insertion correction is $h_n/(6n^4)$.

## 4. A near-matching lower example

Start with the optimal complete biclique and delete a rectangle of width $r=10^{-1234}$ on the smaller side and height $t=(1+3r)10^{-3704}/r$ on the larger side. Write $d=rt$. Counting one-edge triples by their unique missing cross pair gives $\sigma=d(1-r-t)$, strictly between $10^{-3704}$ and $2\cdot10^{-3703}$. Fill all holes first and take the optimal complete-biclique radial order, activating these $t$ columns first. The initial prefix and fills lose exactly $d^2/2$. The larger side grows alone through these columns, so the missing-original cost during the internal clock is exactly $\int_0^t r(t-y)y\,dy=rt^3/6$. All later rewards coincide with the full biclique. Consequently
$$
 q=B_*-d^2/2-rt^3/6>B_*-(1/2+10^{-1233})10^{-7408}.
$$
These are continuum scores. The strict interior placement of $\sigma$ allows arbitrarily close finite realizations by rounding and nested clique growth.

## 5. The optimal leading loss at fixed actual defect

In the same limit model let $Q(u)$ denote the supremum at exactly $\sigma=u$. Then
$$
                \lim_{u\downarrow0}\frac{B_*-Q(u)}{u^2}=\frac12 .
$$
To see the upper bound on scores, let $0<u\le10^{-3412}$ and set $\lambda=(u/10^{-3412})^{1/24}$. Repeat the second row with $L$ multiplied by $\lambda$. The caps on $s_0,r,w,t,D,N$ and the upper on $R$ scale by at most $\lambda^{24}$, the split error by $\lambda^{12}$. Thus $H$ scales by $\lambda^{24}$, $E$ by $\lambda^2$ and $v_0$ by $\lambda$. All hypotheses remain valid. In the projection, the terms of order $E$ scale by $\lambda^2$ and the remaining errors by higher powers. In the good-root tests the lead and degree allowances scale by $\lambda^2$, the lag by $\lambda$, and $\epsilon/v_0$ by $\lambda$. The ratio $2\delta/p_1$ is unchanged. In the final comparison $1/2-B$ is at most $\lambda$ times its endpoint upper, and $C-1$ scales by $\lambda^2$. Since $B/C^2\ge B-(C-1)$, the endpoint check gives
$$
               Q(u)\le B_*-(1/2-.49601\lambda)u^2 .
$$
Conversely use the construction in §4 with $r=u^{1/3}$ and choose $t\in[r^2,2r^2]$ solving $rt(1-r-t)=u$. The two endpoints bracket $u$ for $r<.01$. Now $d/u=1+O(r)$ and $rt^3/d^2=t/r\le2r$. Thus $Q(u)\ge B_*-(1/2+O(u^{1/3}))u^2$. This proves the limit for the one-edge statistic, a different parameter from the prescribed-size edit distance.

Run `python3 -BS verify.py` in this directory and compare [replay.log](replay.log). This is an exact check of the scalar inequalities, with the chronological lemmas as mathematical inputs. It does not exclude all $\sigma>10^{-3412}$ or supply a Lean verification.
