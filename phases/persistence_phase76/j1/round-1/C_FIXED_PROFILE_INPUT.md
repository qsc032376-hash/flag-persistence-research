# LXXV: asymptotic closure of G1–G3 for fixed strictly partial A-profiles

**Scope.** Use the designated-original score and compact marked-law framework of [Junqi’s PR #7](https://github.com/qsc032376-hash/flag-persistence-research/tree/009129a3/workstreams/junqi/exceptional-vertex-rigidity). The ordinary core is complete, of unit mass, at the optimal split \(a=\alpha_*\), \(b=1-a\). The exceptional profile is fixed: almost every root has all its original core neighbours on \(A\), with degree \(d_z<a\), allowing \(d_z=0\). Its root-original graph \(R\) is arbitrary subject to triangle-freeness of the original graph. Set \(D=\mathbb E d_z\), and use the optimal fill–kill debit \(\Lambda_R^*\) of [Youyang’s PR #10](https://github.com/qsc032376-hash/flag-persistence-research/blob/38dde4b6be99af38d918e719f898d78ca89be80b/workstreams/youyang/adaptive-defect-structure/SECOND_ORDER_NONBIPARTITE.md). Let \(e\) denote whole-graph exceptional mass, \(t=e/(1-e)\), and \(q_{\max}=(1+t)^{-4}V(t)\).

**Conclusion.**
\[
\lim_{e\downarrow0}\frac{q_{\max}-B_*}{e^2}
\ =\ \tfrac12a^2F''(a)-\tfrac12(a-D)^2-\Lambda_R^*<0.
\]
Indeed the proof gives \(q_{\max}=F(a/(1+t))-t^2[(a-D)^2/2+\Lambda_R^*]+o(t^2)\). This is a strict asymptotic bound, not the literal same-core domination lemma or a cubic error estimate at the endpoint coefficient. It does not cover a positive mass of perfect clones, a family of profiles converging to such a mass, incomplete cores, or the global conjecture. The relevant gaps were stated in [LXXV, Sec. 4](https://github.com/qsc032376-hash/flag-persistence-research/blob/38dde4b6be99af38d918e719f898d78ca89be80b/workstreams/youyang/adaptive-defect-structure/UNCONDITIONAL_LOSS_ATTEMPT.md#4-the-remaining-gap-open).

## 1. Path estimates

Use the core suffix clock \(s=(x^2+y^2)/2\), where \(x,y\) are the radii of ordinary same-side insertions. Write \(u=a-x\), \(v=b-y\), \(h=ab\), \(L=uv\), \(w=h-L\), and \(E=L-L_{\rm cred}\), where \(L_{\rm cred}\) is the mass of core originals still credited. Projection to the ordinary core gives \(E\ge0\). For \(\delta=B_*-P_0\), both \(\int E\,ds\) and the smoothed priority inversion regret are bounded by \(\delta\). In fact the first is the deficit from capacity on the given path. For the second, pool \(f_m(r)=r(m-r)\) on \([0,3m/4]\) at its mean \(3m^2/16\), and leave its tail intact. Denote the resulting priorities by \(\bar f_A,\bar f_B\). In the pair-of-increments representation of the path score, pooling only increases the score, and choosing the larger priority pointwise attains the optimal path. Thus a rectangle of inverted radial pairs of area \(A_0\) and priority gap \(\xi\) costs at least \(A_0\xi\).

* For \(y\le .47\), \(x=O(\delta)\): all previous \(A\) increments invert against subsequent \(B\) ranks in \([.47,.48]\), with a fixed positive priority gap.
* If \(y\ge .47\) and \(v>.95u\), then \(x>.328>3a/4\); both priorities are unpooled in the inverted rectangle \(x'\in[x-.01v,x], y'\in[y,y+.01v]\). Its priority difference \(\bar f_B(y')-\bar f_A(x')\) is at least \([.47(.99)-.433(1/.95+.01)]v>.004v\), giving \(\delta\ge4\cdot10^{-7}v^3\). Consequently both remaining radii in this region are \(O(\delta^{1/3})\).
* Let \(X\) be the actual active mass on \(A\), so \(X\ge x\) and \(E\ge(X-x)v\). Put \(\eta=\delta^{1/3}/2\). Before \(v=\eta\), \(\int (X-x)\,ds\le\delta/\eta\). At that cut let \(U=a-x\). If \(U\ge24\eta\), the remaining \(A\) ranks \([a-U,a-U/2]\) invert with the completed \(B\) ranks \([b-U/12,b-U/24]\). Their priorities differ by at least \((3a/16-b/12)U>.033U\), since the first interval has pooled priority at least \(3aU/16\) and the latter is unpooled. This gives \(\delta\ge .033U^3/48\). Thus \(U=O(\eta+\delta^{1/3})\). Both the remaining duration and \(X-x\) there are \(O(\delta^{1/3})\), so overall \(\int(X-x)\,ds=O(\delta^{2/3})\).
* The dormant-clock difference is
\[
S(c)=\int_0^c u\,ds-\int_0^c y\,dw=\int_0^{x(c)}[f_A(x)-f_B(y(x))]\,dx.
\]
It is \(O(\delta)\) in absolute value when \(y(c)\le .47\), and \(S(c)\le C\sqrt\delta\) at every cut. To see the latter, replacing \(f_A\) by \(\bar f_A\) increases each prefix integral, and replacing \(f_B\) by \(\bar f_B\) costs at most \(O(\delta)\) since \(x=O(\delta)\) up to \(y=.47\). For \(r=(\bar f_A(x)-\bar f_B(y(x)))_+\), the preceding interval \([y-r/(2b),y]\) consists of inverted \(B\) increments with gap at least \(r/2\). The interval stays nonnegative because \(\bar f_A\le \bar f_B(0)\) and \(\bar f_B\) is \(b\)-Lipschitz. Thus \(\int r^2\,dx\le 4b\delta\) and Cauchy–Schwarz gives the bound.

Also \(w(s)\ge .9s\): \(ay+bx-xy-.9(x^2+y^2)/2\) has indefinite Hessian, is concave on each edge, and is nonnegative at all corners. These estimates use only \(a\in[.432,.433]\).

## 2. Comparator and one-root debit

Make a complete biclique on \(A,B\cup Z\) with the **same radial path**, implemented by nested ordinary cliques. Give all \(A\)-root pairs original status. Insert all \(Z\)-pairs directly after the original prefix, then attach each root to \(B\) at the ordinary endpoint's activation. The ordinary part gets full capacity, so \(P_{0,c}\ge P_0\); these contacts do not kill live core originals. The early \(Z\)-pairs kill clone originals, but the fast one-root comparator does not use their reward at positive core time. Thus G1 costs nothing in this comparator:
\[
J_c=J_f=ah+\int L\,dy,\qquad P_{2,c}=(a^2+h)/2=a/2.
\]
The two quadratic terms are clone-original credits within the prefix and core-original credits on \(Z\)-pairs. All others at grade two are zero. A purely radial check is to prepend a pure \(B\) strip of width \(t\) and translate the remaining path by \(y\mapsto y+t\). The score is the sum of \((h+at)^2/2\), the initial strip integral \(\int_0^t a(b+t-r)r\,dr=ht^2/2+at^3/6\), and the remaining integral \(\int L(ds+t\,dy)\). Tied activation slots are read as limits of finite blocks with ordinary activations first.

For an actual root \(z\) let \(m(s)\) be its unfilled \(A\) mass, \(Q(s)\) its present \(B\) mass, \(c\) its first positive \(B\)-contact cut, and \(\ell_z\) its credited original mass. Prefix original events are included at core coordinate zero. Its one-root score \(J_z\) obeys
\[
J_z-J_f\le \int (Q-y-m)\,dw+\int\ell_z\,ds.
\]
This is Stieltjes integration by parts for the \(A\)- and \(B\)-contact rewards, each bounded by \(L(s)\). A positive mass of \(B\) contacts kills all its \(A\) originals, so \(\ell_z=0\) after \(c\).

For G2 let \(W\) be the active \(A\) endpoints among these credited originals. They are independent in the current ordinary \(A\) graph, and all their internal neighbours are among unfilled \(A\) endpoints. Hence
\[
x^2\le(X-W)^2+2Wm,\qquad x^2\le X^2-W^2.
\]
These give \(W\le m/2+32(X-x)\). If \(m<X/8\), the first inequality gives \(x\le X-W/2\), since \(XW-3W^2/4\ge XW/4\). If \(m\ge X/8\), either \(W\le X/16\le m/2\), or the second inequality gives \(X-x\ge W^2/(2X)\ge W/32\). Now \(\ell_z\le\min(u,d_z)+W\). The \(m/2\) term pays itself from \(\int_{[0,c)}m\,dw\ge .9\int_0^c m\,ds\) by integration by parts for nonincreasing \(m\). The \(X-x\) term costs \(O(\delta^{2/3})\) by Section 1. Up to cut \(c\), therefore, the excess is at most
\[
S(c)-\int_0^c(u-d_z)_+\,ds+O(\delta^{2/3}).
\]
When \(y(c)\le .47\) this is at most \(O(\delta^{2/3})\). Otherwise the initial segment of length \(.47^2/2\) has \(x=O(\delta)\), so the positive part of the displayed \(S\)-minus-penalty term is bounded by \(C\sqrt\delta\,\mathbf 1_{\{a-d_z\le C'\sqrt\delta\}}\). The mean is \(o(\sqrt\delta)\) for any fixed almost surely strictly partial profile; no fixed positive minimum of \(a-d_z\) is needed.

## 3. Premature B contacts

Write \(Z_z=(Q-y)_+\) and \(G_z=(Q-y-m)_+\). At each cut the core capacity deficit satisfies the rectangle bound
\[
E\ge (u-m)_+ Z_z .
\]
Indeed choose subsets of the actual active sets of masses \(x,y\) and remove them. Remaining core credit, bounded by \(uv\), excludes any rectangle connected through the root. The root has at least \(u-m\) present neighbours on the remaining \(A\) and \(Q-y\) on the remaining \(B\). This argument works with conditional pair marks by the triangle rule and Fubini.

It suffices to bound the integrated excess for roots with \(J_z>J_f\); the others contribute no positive error. Uniformly in essential supremum over these roots, \(Z_z=o(1)\) along any \(\delta\to0\). Here is the compactness argument. If a positive-measure offending set has \(Z_z\ge\varepsilon\) at some cut, monotonicity of \(Q\) and uniform \(1/2\)-Hölder continuity of \(y\) allow passage to a common nearby cut on a finite grid (and to a slightly later continuity cut in the limit), with excess \(\ge\varepsilon/2\). Restrict to the offending roots and renormalize, retaining the same core and credited deaths. This is feasible, and leaves \(P_0\) unchanged and \(J>J_f\) after averaging. Re-ranking preserves order; the restricted birth marginals are atomless by absolute continuity. In a compact marked-law limit, \(P_0=B_*\) and \(J_f\to4B_*\): any maximizing core path can be used in PR #7's fast equality construction. Uniform convergence of a subsequence of the radial paths follows from their common Hölder bound (Arzelà–Ascoli), and the Stieltjes path integral converges by continuity of its integrands and monotonicity of the coordinates. Thus the limiting rooted law is tangent-optimal by PR #7. But on that face all \(A\)-type roots, including possible perfect-clone limits, make no premature \(B\) contacts (PR #7, optimization Sections 5–6). The excess at a continuity cut contradicts this. Core-projected cuts can equivalently be recovered from the core internal event rank; the rank marginal is continuous and the cut can be shifted to the right to avoid atoms of the limiting contact law.

For \(x\le .2\) and \(G_z>0\), \(m<Z_z=o(1)\), \(u\ge .232\), so \(E\ge .1G_z\). Hence \(\int G_z\,ds\le10\delta\) in this region, uniformly. In radial integration \(dw=v\,dx+u\,dy\), split each of \(x,y\) at \(\rho\). The near-zero part is \(O(\rho\sup G_z)\); elsewhere \(ds=x\,dx+y\,dy\) gives \(O(\delta/\rho)\). Optimizing yields \(o(\sqrt\delta)\).

For \(x>.2\), the case \(y<.47\) is excluded by Section 1 for sufficiently small \(\delta\). With \(v\le .95u\), positive \(G_z\) requires \(m<Z_z\le v\); hence \(E\ge .05u G_z\), and \(dw\le5u\,ds\) gives \(O(\delta)\). With \(v>.95u\), both remaining radii are \(O(\delta^{1/3})\), so \(h-w=O(\delta^{2/3})\) and \(G_z\le v=O(\delta^{1/3})\). The monotonicity of \(w\) bounds the integral over the entire bad region by \(O(\delta)\). Therefore the integrated mean post-contact gain is \(o(\sqrt\delta)\). Sections 2–3 prove \(J\le J_f+o(\sqrt\delta)\).

## 4. Assemble G3 and the coefficient

Any optimizing sequence \(t\downarrow0\) approaches the joint face by the compactness and first-variation argument of PR #7. One has an attaining first-order test schedule on that face (full \(A\) contacts by zero and all \(B\) contacts at activation). By continuity of the disjoint ordered-pair coefficient in the marked laws and Youyang's fill–kill inequality on the face,
\[
P_2\le a/2-(a-D)^2/2-\Lambda_R^*+o(1).
\]
Thus G3 does not need a defect rate. An explicit off-face bound is also possible. If \(\sigma=\int\mathbb E m(s)\,ds\), \(\gamma=\int\mathbb E\ell_z(s)\,ds\), the grade-two reward of \(R\) originals at core events is at most \(\sigma/a\) (alive requires \(m_i+m_j\ge a\), integrate over unordered pairs). At an early cut \(r>0\), the root witness gives \(a\,\mathbb E Q(r)\le h-L_{\rm cred}(r)+b\sigma/r\). By monotonicity of credited live mass and averaging \(E\) over \([r,2r]\), \(h-L_{\rm cred}(r)\le 2\sqrt r+\delta/r\). The grade-two reward of \(A\)-originals on another root’s \(B\) events is at most \(D\mathbb E Q(r)+b\gamma/r\), by the early/late split. The relative \(A\)-fill order always incurs at least the fill–kill debit, as any extra death only reduces its credits. These give the error bound \(\sigma/a+2\sqrt r+(\delta+b\sigma+b\gamma)/r\), for \(0<r<(a^2+b^2)/4\). Both \(\sigma,\gamma\to0\) on approach to the fixed all-partial face.

To retain the core regret in the comparison, starting with the **same path** alone is not enough: \(P_{0,c}-P_0\) might be smaller than \(\delta\). Instead use the unperturbed fast coefficient to compare the \(K\) ratios on all radial paths. Let \(\delta_c=B_*-P_{0,c}\le\delta\) and \(j_f=J_f-4B_*\). The exact complete-biclique bound for the comparator for every \(\tau>0\) is
\[
P_c(\tau)\le (1+\tau)^4 F(a/(1+\tau)).
\]
Its quadratic coefficient is \(a/2\); higher terms are uniformly bounded. Thus
\[
\tau j_f\le \delta_c+\tau^2 C_*^{\rm fast}+O(\tau^3),\qquad
C_*^{\rm fast}=6B_*+\tfrac12a^2F''(a)-a/2>0
\]
(the positivity is already certified in PR #7). Taking \(\tau=\sqrt{\delta/C_*^{\rm fast}}\) gives \(j_f\le2\sqrt{C_*^{\rm fast}\delta}+O(\delta)\). The actual \(J-4B_*\) then satisfies the same estimate up to \(o(\sqrt\delta)\). Consequently \(K(p)\le C_*^{\rm fast}\) on every joint-face limit of the fixed profile. For \(\delta=0\) use the direct face bound. Applying the exact upper-envelope formula (S) in PR #7 gives the asserted whole-graph coefficient. In particular the proof does not charge a core-score loss as if it were a one-root loss.

## 5. Matching lower construction

Let \(G\) be the unordered mass of the \(R\)-originals in root-population units. Take the optimized expanded biclique with smaller-side fraction \(a/(1+t)\), and arrange its fast-side ranks so that \(Z\) is first (possible for all small \(t\)). In the actual schedule insert the original prefix, then fill the missing \(A\)-root pairs in a fill–kill order within \(o(1)\) of \(\Lambda_R^*\). Before the internal core clock begins no core original dies during these fills: the only same-side events present are root-original pairs, and no root has any \(B\) contact. Root–\(A\) originals die during the fills exactly as in Youyang’s column game, since the ordinary \(A\) side is internally empty. The prefix and fill score is therefore
\[
\tfrac12(h+Dt+Gt^2)^2+h(a-D)t+t^2[D(a-D)-\Lambda_R^*]+o(t^2).
\]
Here credit from \(R\)-originals on fills is merely \(O(t^3)\). Complete the \(Z\)-clique next, as in the expanded biclique. Its missing-pair events credit \(h(1/2-G)t^2+O(t^3)\) instead of \(ht^2/2+O(t^3)\) in the comparator; the \(hGt^2\) difference cancels the \(R\)-originals’ prefix credit. The remaining prefix and fill difference is exactly the quadratic missing-mass square and \(\Lambda_R^*\), up to \(o(t^2)\). After the \(Z\)-clique is complete, all root–\(A\) and root–root originals are dead in mass and the two graphs have the same state, so their subsequent rewards agree. Approximate marked schedules by finite blocks as in the baseline framework. Since \(F'(a)=0\), this lower bound and Section 4 establish the exact displayed limit.

**Reproducibility and attribution.** The baseline marked-law construction, tangent equality chronology, and exact envelope (S) come from Junqi’s PR #7; the target, the root-fill game, and the on-face coefficient come from Youyang’s PR #10. The estimates here close the fixed-profile asymptotic version by a different comparator, without claiming the same-core DL in PR #10. This is a continuum designated-original result; finite instances retain the standard \(O(1/n)\) overlap correction from the marked-law framework.
