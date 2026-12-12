# Attachment over a core with only a mean hole bound

**PROVED — ANALYTICAL, RESTRICTED CLASS.** Theorem 1 (arbitrary support). Use core units of mass one. The ordinary core is bipartite with parts \(a,b=1-a\), where \(a\to\alpha_*\). Its arbitrary binary cross omissions have total mass \(D=O(t^2)\). Add exceptional mass \(t\downarrow0\). All exceptional original core neighbors belong to \(A\), with each exceptional degree at most \(a-\rho\) for a fixed \(\rho>0\). Exceptional-to-exceptional originals may be any admissible triangle-free pattern. With \(\bar d\) the mean exceptional original degree into \(A\), the unrestricted-order upper bound in core units is
\[
 V_H(t)\le (1+t)^4 F(a/(1+t))-\tfrac12t^2(a-\bar d)^2+o(t^2).       \tag{1}
\]
The little-oh is uniform along the indicated families for fixed \(\rho\) and fixed bound on \(D/t^2\). No marginal or supporting-rectangle condition is imposed on the core omissions. The proof permits positive ordinary degrees to be arbitrarily concentrated. The ordinary core itself has no internal originals; a separate deletion extension is given below.

For the assignment's two-class graph, take the whole-graph exceptional mass \(r\) and normalize the core by \(U=1-r\). Then \(t=r/U\), \(a=\alpha_*/U\), and \(\bar d=\sqrt r/U\). Thus the completed smaller proportion is exactly \(\alpha_*\), and dividing (1) by \((1+t)^4\) gives
\[
       q(H)\le B_*-\tfrac12\alpha_*^2 r^2+o(r^2).
\]
The same bound holds with any fixed multiple \(Lr^2\) of *arbitrarily placed* ordinary cross omissions. For the binary band one obtains a further strictly negative coefficient in §5. For that band, §5 records the matching value. The theorem here also applies when the missing pairs have arbitrarily large maximal endpoint degree. [Two-class construction](TWO_CLASS_RESIDUAL_MODEL.md)

## 1. A mean-error bound for the four-core live mass

First impose an upper bound \(\kappa\) on original missing degree at each ordinary vertex, in core mass units. Choose \(\kappa>0\) arbitrarily small but fixed until §4. At a given core-internal clock \(s=i+j\), set \(x=\sqrt{2i},y=\sqrt{2j}, u=a-x,v=b-y,L=uv\). Write \(X=x+g_A\), \(Y=y+g_B\) for the internally active masses and \(\ell\) for the creditable core original mass, retaining all exceptional witnesses. The projected all-core score is \(P_0\) and its deficit is \(\delta=F(a)-P_0\). Write \(I\) for the complete-core inversion integral. It is at most the full radial path regret.

**Uniform state lemma.** The live mass at *internally active* \(A\) endpoints obeys
\[
                  \ell_{A,\mathrm{active}}\le 3\kappa g_A+4D.      \tag{2}
\]
The bound holds at arbitrary cuts including root-contact bursts. At an active row every current internal neighbor misses all that row's live opposite neighbors; hence the live degree of that row is at most \(\kappa\). For \(x>0\), partition the columns by their original missing degree being at least \(x/4\). These heavy columns have total mass at most \(4D/x\). Their contribution from active rows is at most
\[
 (x+g_A)\min(\kappa,4D/x)\le 4D+\kappa g_A.
\]
On every other column, a row carrying a live edge has internal degree less than \(x/4\): each of its internal neighbors must be an omission of this column. Let \(w\) be the mass of positive internal degree at most \(x/4\). Counting edges among the other active vertices and incidences at the low-degree vertices gives
\(x^2\le (X-w)^2+xw/2\). If \(X-w\ge x\) then \(w\le g_A\). Otherwise factor the difference of the squares, divide by \(x+X-w\ge x\), and get \(w-g_A\le w/2\). These rows together have live mass at most \(2\kappa g_A\). When \(x=0\) there is no positive-mass activation. This proves (2), with the transposed statement on \(B\).

Let \(S=L-(u-g_A)(v-g_B)\), so \(S\ge(vg_A+ug_B)/2\). Let \(E_0\) be the mass in the true inactive rectangle not credited at this cut, including pairs that were originally absent. Close to a competitive limiting path, fix a small \(\eta>0\) independent of \(D,t,\kappa\). On \(u,v\ge\eta\), choosing \(\kappa\le\eta/12\) gives from (2)
\[
                    L-\ell\ \ge S/2+E_0-8D.                        \tag{3}
\]
On the complement one can arrange \(x,y\ge c>0\). Indeed the maximizing path ends both sides together and has \(y\) strictly below \(b\) while \(x=0\). Compactness of this path gives such a choice of \(\eta,c\) even after small uniform path perturbations.

Use *common fractional endpoint weights* on this latter region. In \(A\) put \(w_A(z)=\min(1,2\deg_{J[A]}(z)/x)\), then scale down uniformly to total mass exactly \(x\). Before scaling the total \(W\) is at least \(x\): if \(k\) is the mass of unit-weight vertices, \(x^2\le k^2+x(W-k)\le\max(W^2,xW)\). The first inequality counts edges inside the unit-weight set and all incidences outside it. Use the transposed construction in \(B\) with total \(y\). On live pairs the internal row degree cannot exceed the column's original missing degree; thus \(\int_{\mathrm{live}}w_A\le 2aD/x\), and similarly \(\int_{\mathrm{live}}w_B\le2bD/y\). Define
\[
 E_1=L-\int_{\mathrm{live}}(1-w_A)(1-w_B)\ge0.
\]
Now \(L-\ell\ge E_1-(2a/x+2b/y)D\). These weights need only be common to all rows or columns and measurable at each cut. They need not form a nested collection. [Original weighted capacity lemma](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md)

Consequently \(\ell\le L+CD\) pointwise throughout near-optimal paths, including contact and fill clocks. Integrating (3) and its weighted replacement gives
\[
 \int_{u,v\ge\eta}(S+E_0)\,ds
     +\int_{\min(u,v)<\eta}E_1\,ds\le C'(\delta+D).               \tag{4}
\]
Indeed putting all core fills into the complete-core prefix already covers their actual core reward and the core-original prefix reward. The radial path has score at most \(F(a)\). For initial localization one does not need (4): switching off weighted activity on axes of radius below \(\sqrt D\) gives \(\ell\le L+C\sqrt D\) at *all* cuts. If \(P_0\to B_*\), the radial regret tends to zero and its unique optimizing path is the uniform limit. This justifies the near-optimal path condition above. For the first inequality one may equivalently pass along a near-maximizing sequence as in §3.

One also has the **separate**, sharper estimate
\[
                    \delta\ge(1-C_0\kappa)I.                      \tag{5}
\]
Here take \(\kappa\le10^{-52}\). On competitive paths the proof of the uniform maximum-missing-degree theorem charges every positive \(M\)-multiple to the debit of its actual core fill. Its sole remaining positive term is \(\int_{y\le .49}\kappa x\,ds\le .256\kappa x_0\), and the inversion rectangle there gives \(I\ge2\cdot10^{-6}x_0\). The two macroscopic excursions treated separately in that proof are absent when the path converges to the maximizing path. Thus one can take \(C_0=128000\), with positive denominator. Conservative core credit tags and exceptional witnesses only decrease \(P_0\). Estimate (4) will multiply a little-oh and (5) will control the radial gain; their right sides are never added as two credits for the same lost edge. [Maximum-degree proof and its fill charges](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md) · [Radial path and inversion identities](../second-order-rigidity/CORE_ORDER_STABILITY.md)

## 2. Root clocks at mean-error scale

Sort all core originals before the other originals, which preserves the entire prefix area and all suffix states. For a typical distinguished exceptional vertex let $C_A,C_B$ be its cumulative contact masses on the projected internal clock, including originals, and let $d$ denote its original degree. The radial fast-root benchmark is $J_f(Y)=aL(0)+\int L\,dy$. The actual one-root coefficient obeys
$$
                       J_z\le J_f(Y)+o(\sqrt{\delta+D}).           \tag{6}
$$
Use the sequence sense of this inequality: if false, choose a typical violating root along a near-competitive sequence. Projection to the atomless mixture clock of its unary contact marks and the core pair marks gives a complete-core maximizing limit, since $D\to0$ and $P_0\to B_*$. Its root gain is at least $4B_*$ and its original degree is at most $\alpha_*-\rho$. The complete-core equality theorem forces the $B$ contacts to be at activation, or $C_B\to y_*$ uniformly: weak convergence of contact measures implies uniform convergence of CDFs at this continuous limit. These are exactly the hypotheses of the rooted compactness and equality proof in the cited chronology theorem. The extra $D$ vanishes in the pair-original indicators. Neither triangle constraints, which are closed, nor conservative death tags are relaxed when removing this vanishing discrepancy in the limit. In particular $\sup|C_B-y|\to0$. [Rooted clocks, extraction, and equality characterization](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md)

Let $p(s)$ be the surviving original mass of this root at a core internal event. The rectangle of its $p(s)$ surviving $A$ endpoints and $C_B(s)$ present contacts has no originally present ordinary cross pairs, by the triangle condition. Hence $p(s)C_B(s)\le D$. Take $D>0$ and let $s_0$ be the projected coordinate where $C_B$ first reaches or exceeds $\sqrt D$ (use the infimum and either endpoint at jumps). Since $y_*(s)>0$ at every positive internal coordinate, $s_0\to0$. Beyond $s_0$ we have
$$
 \frac{p(s)}{\sqrt D}\le \min(1,\sqrt D/C_B(s)).
$$
The right side tends to zero at every fixed positive internal coordinate. Dominated convergence, after linearly rescaling the bounded clock intervals, gives $\int_{s>s_0}p(s)\,ds=o(\sqrt D)$. If $D=0$, use the complete-core root inequality directly. Single cuts have zero internal event mass. The $D$ core-fill events earn at most $dD$ on this root's own originals. At all its contact times the ordinary live mass is at most $L+CD$, by §1. Write $m=a-C_A$. Integration by parts in the continuous $L$, retaining all initial and terminal contact bursts, therefore gives
$$
 J_z-J_f(Y)\le d s_0+\int(C_B-y-m)(-dL)+o(\sqrt D)+O(D),
 \qquad -dL=v\,dx+u\,dy.                                         \tag{7}
$$
Through $s_0$, the positive $C_B$ term costs at most $\sqrt D[L(0)-L(s_0)]=o(\sqrt D)$. Drop $-m$ there. Combining the rest with $d s_0$ gives
$$
 \int_0^{s_0}(d x-yv)\,dx+(d-u)y\,dy\le d\,x(s_0)^2/2=O(I^2).
$$
Indeed $u>d$ there by the fixed margin, and $x(s_0)=O(I)$ by the initial inversion bound since $y(s_0)<.49$ eventually.

After $s_0$, put $W=(C_B-y-m)_+$. Then $\|W\|_\infty=o(1)$, $W\le v$, and wherever $W>0$ we have $m=o(1)$ uniformly and $m<v$. Fix $1<c_1<b/a$ with uniform margins, and consider $G=\{u\ge u_0\}\cup\{u\ge c_1v\}$ for small fixed $u_0>0$. On $G$, $v/u$ is bounded and on $G\cap\{W>0\}$ one has $u-m\ge\gamma u$ for some $\gamma>0$.

In the interior region of (3), the root's contacts among the *truly inactive* columns have mass $p_B\ge W-g_B$, and those among the truly inactive rows have mass at least $(u-m-g_A)_+$. All pairs of these contact sets fail to earn an ordinary-original credit, either by omission or by the root witness, so $E_0\ge p_B(u-m-g_A)_+$. If $g_A\ge\gamma u/2$, charge $uW\le uv\le2vg_A/\gamma$ to $S$; otherwise $uW\le 2E_0/\gamma+u g_B$. In the late region of (4), the contact masses weighted by $1-w_B$ and $1-w_A$ are respectively at least $C_B-y\ge W$ and $C_A-x=u-m\ge\gamma u$ where $W>0$. Their product charges to $E_1$, because any contact pair is uncredited by the same triangle rule. These arguments condition on a typical root and use the corresponding unary marks and Fubini. Thus (4) gives $\int_G uW\,ds=O(\delta+D)$ for each such root.

For $f=uW\mathbf{1}_G$, split the $x$ integral at any positive $h$ to bound it by $h\|f\|_\infty+h^{-1}\int xf\,dx$; do the same on $y$. Optimizing $h$ and using $ds=x\,dx+y\,dy$ shows $\int_G W(-dL)=o(\sqrt{\delta+D})$. On the complement, the terminal priority inversion estimate gives $\int_{G^c}v^2(dx+dy)\le C I$ for $u_0$ sufficiently small. Since $u<c_1v$ and $W\le v$, this pays the remainder by $O(I)$. The estimate is solely a radial ordering inequality; the proof charges a fixed interval of wrong-priority opposite ranks to each increment there. This and (5) prove (6), also for the averaged root coefficient by selecting a violating typical root. [Proof of the terminal inversion estimate, §3](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md)

## 3. Maximizing with fixed truncation cap

Expand the disjoint-pair objective in core units as $P_0+tJ+t^2P_2+O(t^3)$, with bounded higher coefficients and actual triangle witnesses retained. Near a putative fixed quadratic violation of (1), boundedness forces $P_0\to B_*$. The radial contact inequality is
$$
 J_f(Y)\le J_f(Y_*)+\sqrt{2 I_f(a) I},\qquad J_f(Y_*)=4F(a)-aF'(a).
$$
Since $D=O(t^2)$, (5)–(6) bound the difference from $F(a)+tJ_f(Y_*)$ by $-\delta+O(t\sqrt\delta)+o(t\sqrt{\delta+D})+O(t^2)$. Consequently a candidate violating sequence has $\delta=O(t^2)$. It must also have $J\to4B_*$, by comparison of the linear term from below and the rooted upper from above. On the resulting joint maximizing face, if necessary along a subsequence on which $\bar d$ converges, the complete-core two-root upper is
$$
                       P_2\le a/2-(a-\bar d)^2/2+o(1).
$$
This bound allows arbitrary exceptional-to-exceptional originals. Their endpoints share the smaller-side contacts at core clock zero, so they earn nothing on positive internal core events in the limiting law. The other endpoint arrangements are the direct fast-face coefficient. Sampling the two roots and the ordinary endpoints together retains any dependence between the root neighborhoods. [Direct face computation](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Internal-original comparison](../second-order-rigidity/INTERNAL_EDGE_COMPARISON.md)

Now (5) and completion of the square give
$$
 -\delta+t\sqrt{2I_f(a)I}\le \frac{I_f(a)t^2}{2(1-C_0\kappa)}.
$$
The reference expansion is
$$
 (1+t)^4F(a/(1+t))
   =F(a)+tJ_f(Y_*)+\tfrac12t^2[a+I_f(a)]+O(t^3).
$$
Thus (1) holds up to the additional error $O(\kappa t^2)+o_\kappa(t^2)$. The implied constant in the first term can be uniform for $0<\kappa\le10^{-52}$ sufficiently small, since it comes only from the denominator and $I_f(a)$ is locally bounded. [Radial bound and Taylor identity](../second-order-rigidity/CORE_ORDER_STABILITY.md)

## 4. Trimming at two separate limits

Given mean omitted mass $D=O(t^2)$, mark all ordinary vertices of either side with missing opposite degree exceeding $\kappa/2$. Write $s_A,s_B$ for their masses and $s=s_A+s_B\le4D/\kappa$. Fix $\kappa$ as in §3 throughout the limit $t\to0$. The residual ordinary core of mass $1-s$, renormalized to one, has missing degrees at most $\kappa$ eventually and still has $D'=O(t'^2)$ with $t'=t/(1-s)$. The root degree margin decreases by at most $o(1)$.

Let $w=1+t-s$ be the *total residual* mass, including the exceptional vertices. Its cut close to the optimum biclique puts all retained exceptional vertices on the larger side. Every cross or internal discrepancy touching an exceptional vertex has mass $O(t)$, ensuring the relative tangent applies when reinserting the marked mass. In original core units this gives
$$
                      V(H)\le V(H_0)+4B_*s w^3+o(s).
$$
For $s=0$ no comparison is required. The cited relative tangent is uniform even for marked populations tending to zero faster than any other parameter: its remainder divides only the one-mark contribution and it keeps the optimal valuation of the actual induced graph. Its nonnegative individual root losses may be discarded for an upper bound here. [Relative tangent theorem (D1)](../second-order-rigidity/MINIMUM_TOTAL_DEGREE.md)

Let $h_A$ be the average exceptional original degree lost in the deleted rows, so $0\le h_A\le s_A$. Applying §3 on the residual core and restoring its fourth-power mass gives
$$
 V(H_0)\le w^4F((a-s_A)/w)
    -\tfrac12t^2[(a-s_A)-(\bar d-h_A)]^2+O(\kappa t^2)+o_\kappa(t^2).
$$
In both evaluations the arguments of $F$ approach $\alpha_*$, where $F'=0$. The mean value theorem thus gives
$$
 (1+t)^4F(a/(1+t))-w^4F((a-s_A)/w)=4B_*s w^3+o(s).
$$
The squared correction changes by $O(t^2s)$. Since $s=O_\kappa(t^2)$, all the displayed relative remainders are $o_\kappa(t^2)$. Taking an upper limit divided by $t^2$ and then $\kappa\downarrow0$ proves (1).

**Extension to triangle-free ordinary cores.** The original ordinary graph may have internal edges in both classes for this same cut, provided the ordinary cross-omission mass is $D=O(t^2)$. After trimming as above, any two retained vertices on a side have positive common original opposite-neighbor mass: each misses at most $\kappa/2$ and both sides have mass bounded below. Thus all ordinary internal original edges disappear on the induced residual core. The same relative tangent allows every incidence on the removed mass, including these internal originals. This proves (1) unchanged for this larger class.

The calculation uses continuum scores. For finite deterministic prefixes its upper holds with an additive $2/n$ in whole-graph score by the standard equal-independent-blow-up comparison: preserve every original block chronology and append the within-clone pairs. Credits using four distinct original labels lift; the repeated-label terms cost at most $2n^3$ before normalization. The little-oh has an existential uniformity threshold, for fixed degree margin and fixed bound on $D/t^2$, not an effective threshold in $n$.

## 5. The separate band loss

For the binary cyclic band in the assignment the stronger result on the full two-class model is
$$
 q(H)=B_*-\bigl(\alpha_*^2/2+L\Gamma_*\bigr)r^2+o(r^2),\qquad
 \Gamma_*=\int(1-x_*/a-y_*/b)_+\,ds.                              \tag{8}
$$
Here $a=\alpha_*,b=1-a$ in the limiting radii. The arbitrary-support theorem above proves the first negative term even when individual ordinary missing degrees can stay macroscopic. The additional term and matching construction for (8) use the band geometry. The companion proof reserves a fixed fraction of the static cost of truly inactive omissions and then takes this fraction to one. It constructs an attaining order even in the presence of original exceptional bonds. [Two-class upper and matching construction](TWO_CLASS_RESIDUAL_MODEL.md) · [Diffuse masks with general ranked marginals](DIFFUSE_MASK_VALUE.md)

For an independent evaluation of its static constant, put $y_0=(b+\sqrt{b^2-3a^2/4})/2$, the height of the initial pure $B$ block. On that block $ds=y\,dy$ and the integrand is $1-y/b$. On the next $A$ block at $y=y_0$, it is positive up to $x_c=a(1-y_0/b)$, with $0<x_c<3a/4$ because $y_0>b/2$. Later both coordinates are nondecreasing and no more contributes. Thus
$$
 \boxed{\displaystyle \Gamma_*=\frac{y_0^2}{2}-\frac{y_0^3}{3b}
                      +\frac{a^2}{6}(1-y_0/b)^3}>0.              \tag{9}
$$
To check sharpness for the ordinary band alone, write rows and columns in unit circular coordinates $z,w$ with omissions confined to a strip of width $\theta$ along $z=w$ modulo one, with uniform marginals. Activate rows in decreasing $z$, columns in increasing $w$. At any cut the inactive rank tests are $z\le1-x/a$, $w\ge y/b$. Under the normalized band measure their intersection differs in probability from $(1-x/a-y/b)_+$ by at most $2\theta$: conditional on the offset, translation of either cut interval by at most $\theta$ changes at most $2\theta$ of its measure. Fill all ordinary holes initially, then follow the full optimal nested-clique order with these ranks. Its prefix/fill debit is $D^2/2$. In the suffix the ordinary original deficit is exactly the ordinary holes in the inactive rectangle, so its extra loss is $\Gamma_*D+o(D)$ along $a\to\alpha_*$. Conversely the union bound applies to every ranking with uniform marginals and gives the same integral from below in the diffuse-mask proof. This verifies the first-order ordinary-core coefficient independently of any assumptions on the exceptional bond schedule.
