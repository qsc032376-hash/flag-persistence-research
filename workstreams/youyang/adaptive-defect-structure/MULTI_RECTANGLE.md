# Multi-rectangle defect inequality under arbitrary chronology

**Main result (PROVED — ANALYTICAL + EXACT CERTIFICATE).** Fix a cut $(A,B)$ with $a=|A|/n\in[0.42,0.45]$, $b=1-a$. Let $H\subseteq K_{A,B}$ be a bipartite designated prefix with hole set $M=K_{A,B}\setminus H$. The holes may form any union of rectangles, overlapping, nested or concentrated, or no rectangles at all. Suppose every vertex misses at most $r_0n$ opposite vertices, with $r_0=10^{-4}$. Then every chronology satisfies

$$
q(H)\ \le\ F(a)-\tfrac12 D^2,\qquad D=|M|/n^2 .\tag{M}
$$

A chronology is any interleaving of fills and internal insertions after the prefix. The precise statement is Theorem M in §5. Because $F(a)\le B_*$, every such prefix with $D>0$ is strictly excluded from the benchmark: $q(H)\le B_*-D^2/2$. The coefficient $1/2$ cannot be improved in this class (§6).

The cap $10^{-4}$ forces $D\le 4.5\cdot10^{-5}$. That is the explicit locality radius for this class. For comparison, the general local theorem of PR #9 has radius $10^{-1000000}$, and the maximum-missing-degree theorem of PR #8 needs a row cap of $10^{-52}$.

Notation follows `../../junqi/BIPARTITE_OPTIMUM.md` and `../../junqi/TRANSFER.md`. $Q_H(\pi)=\sum_{e\in H}(d_e-b_e)$, where $d_e$ is the time edge $e$ first lies in a triangle and $b_e$ is its insertion time. $Q^*(H)=\max_\pi Q_H(\pi)$ and $q=\limsup Q^*/n^4$. $F$ is the complete-bipartite profile (3) of that note.

---

## 1. The exact ledger (Theorem L)

Fix $H=K_{A,B}\setminus M$, with $|A|=p$, $|B|=q$, $m=|M|$ and $h=pq-m$. After the prefix, each step is either a **fill** of a hole or an **internal** edge. Consider any moment of the suffix. Let $e_A$ be the number of internal $A$ edges present and $\kappa_A=\kappa(e_A)$ the least $\kappa$ with $\binom\kappa2\ge e_A$. Let $\mathrm{Act}_A$ be the set of $A$ vertices with an internal neighbour, with $k_A=|\mathrm{Act}_A|$. Put $g_A=k_A-\kappa_A\ge0$ and $I_A=A\setminus\mathrm{Act}_A$. Define the $B$ quantities in the same way. Let $U\subseteq M$ be the set of holes not yet filled, with $\mu=|U|$. Write $L$ for the number of live originals.

**Theorem L (finite, exact, every chronology).**
$$
Q_H(\pi)=Q^*(K_{p,q})-\frac{m(m+1)}2-\sum_{\rm fills}\mathrm{Dead}_f+\sum_{\rm internal}\Big[(p-\kappa_A)(q-\kappa_B)-|M\cap I_A\times I_B|+\mathrm{Res}_i\Big]-\mathrm{Reg}(\pi),
$$

- $\mathrm{Dead}_f=h-L$ is the number of dead originals at fill $f$.
- $\mathrm{Res}=T_A+E_B-S$, where:
  - $T_A$ counts live originals with an active $A$ endpoint;
  - $E_B$ counts live originals from $I_A$ to $\mathrm{Act}_B$;
  - $S=(p-\kappa_A)(q-\kappa_B)-|I_A||I_B|=g_A(q-\kappa_B)+g_BI_A\ge0$.
- $\mathrm{Reg}(\pi)=S^*(p,q)-\sum_{\rm int}(p-\kappa_A)(q-\kappa_B)\ge0$, where $S^*$ is the lattice-path optimum.

Moreover $Q^*(K_{p,q})=pq(pq+1)/2+S^*(p,q)$.

*Proof.* The prefix contributes $h(h+1)/2$, since a bipartite graph has no triangles. At a fill, $L=h-\mathrm{Dead}_f$. The sum $h(h+1)/2+mh$ equals $pq(pq+1)/2-m(m+1)/2$. Live originals split into three disjoint classes: both endpoints isolated, an active $A$ endpoint, or an isolated $A$ endpoint with an active $B$ endpoint. Hence $L=|H\cap I_A\times I_B|+T_A+E_B$. Also $|H\cap I_A\times I_B|=|I_A||I_B|-|M\cap I_A\times I_B|$. For $K_{p,q}$ we have $|I_A|\le p-\kappa(e_A)$, since $e_A\le\binom{k_A}2$. Nested cliques attain this at every edge count, so the maximum over orders is the lattice-path maximum $S^*$. ∎

Exhaustive checks confirm $Q^*(K_{p,q})=pq(pq+1)/2+S^*(p,q)$ for every $p\le q$, $p+q\le9$ (`qstar.cpp`). The identities L1, L2 and the inequalities $\mathrm{Reg}\ge0$ and $Q_H(\pi)\le Q^*(H)$ are replayed on 400 random chronologies (`ledger_check.py`). These include fill-first, random and late-fill schedules.

**Continuum form.** Normalise vertices by $n$ and edges and time by $n^2$. Let $x=\sqrt{2e_A}$ and $y=\sqrt{2e_B}$. The internal steps trace a monotone path from $(0,0)$ to $(a,b)$ with $d\tau=x\,dx+y\,dy$. Then
$$
q\ \le\ \tfrac12a^2b^2-\tfrac12D^2+\Phi(\text{path})+\int\mathrm{Res}\,d\tau-\int_{\rm fills}\mathrm{Dead}\,d\varphi,\qquad
\Phi=\int(a-x)(b-y)\,d\tau .\tag{1}
$$
Here $\sup_{\rm paths}\Phi=F(a)-a^2b^2/2$ (BIPARTITE_OPTIMUM, Theorems 1–2), so $\tfrac12a^2b^2+\Phi\le F(a)$. Everything below bounds $\mathrm{Res}$ and pays for it.

## 2. Structure of live originals

Let $r_A=\max_{w\in A}\deg_U(w)$ and $r_B=\max_{v\in B}\deg_U(v)$. These are bounded by the original missing-degree caps.

**Lemma W (witness inclusion).** Suppose $u\in\mathrm{Act}_A$ and $uv$ is a live original. Then $N_A(u)\subseteq N_U(v)$, so $\deg_A(u)\le r_B$, and $u$ has at most $r_A$ live originals. Symmetrically, if $v\in\mathrm{Act}_B$ and $uv$ is live, then $N_B(v)\subseteq N_U(u)$.

*Proof.* Take $w\in N_A(u)$. If $vw$ were present, $uvw$ would be a triangle. Every original cross pair is present, so $vw$ is an unfilled hole. The live partners of $u$ lie in $N_U(w)$. ∎

For $v\in B$ let $\Lambda_v=\{u\in\mathrm{Act}_A: uv\text{ live}\}$. By Lemma W, **$\Lambda_v$ is independent in $G_A$**: if $u'\in N(u)\subseteq N_U(v)$, then $u'v$ is not an original. Let $\Lambda_A=\bigcup_v\Lambda_v$, $\lambda_A=|\Lambda_A|$ and $\Delta_A=\sup_w|N_A(w)\cap\Lambda_A|$.

**Lemma C (set capacity).** For $S\subseteq\mathrm{Act}_A$ with $\sigma_S=\sum_{u\in S}\deg_A(u)$:
$$|S|\le g_A+2\sigma_S/x\quad\text{(continuum)},\qquad |S|<g_A+1+2\sigma_S/(\kappa_A-2)\quad\text{(finite, }\kappa_A\ge3).$$

*Proof.* Edges either avoid $S$ or touch it, so $e_A\le\binom{k_A-|S|}2+\sigma_S$. Put $d=|S|-g_A\ge1$. Since $e_A>\binom{\kappa_A-1}2$, we get $\sigma_S>\binom{\kappa_A-1}2-\binom{\kappa_A-d}2=(d-1)(2\kappa_A-d-2)/2\ge(d-1)(\kappa_A-2)/2$. ∎

With the caps, Lemma W gives $\sigma_{\Lambda_A}\le r_B\lambda_A$. Hence $\lambda_A\le g_Ax/(x-2r_B)$ when $x>2r_B$. With $x\ge Kr_B$ this is $\lambda_A\le(1+\epsilon)g_A$, where $\epsilon=2/(K-2)$.

**Lemma WC (weighted capacity).** For $\phi:\mathrm{Act}_A\to[0,\infty)$,
$$\int\phi\le\mathrm{top}_{g_A}(\phi)+\frac2x\int\phi\deg_A ,$$
where $\mathrm{top}_g$ is the largest integral of $\phi$ over a set of mass $g$. In finite form, replace $g$ by $g+1$ and $x$ by $\kappa-2$.

*Proof.* By Lemma C, every level set satisfies $|\{\phi>t\}|\le\min(|\{\phi>t\}|,g_A)+\frac2x\sigma_{\{\phi>t\}}$. Integrate over $t$. ∎

**Lemma T (triples; overlap control).** Let $W_A=\int_{\mathrm{Act}_A}\ell(u)\deg_A(u)$, where $\ell(u)$ is the number of live originals at $u$. Then
$$W_A\ \le\ \sum_{(w,v)\in U}|N_A(w)\cap\Lambda_A|\ \le\ \mu\,\Delta_A .$$
Each unfilled pair $(w,v)$ is charged once for each $u\in N(w)\cap\Lambda_A$. Different $u$ sharing $w$ are counted separately, so nothing is counted twice. The $B$-side triples split by whether the $A$ endpoint is active or isolated, and the two parts use disjoint sets of unfilled pairs.

*Proof.* Each triple $(u,v,w)$ with $uv$ live and $w\in N_A(u)$ has $(w,v)\in U$ by Lemma W. ∎

**Lemma P (pointwise multi-defect inequality; no caps needed).**
$$
L\ \le\ (a-x)(b-y)-|M\cap I_A\times I_B|+\frac{2}{x}W_A+\frac2y W_B\ \le\ (a-x)(b-y)-|M\cap I_A\times I_B|+2\mu\Big(\frac{\Delta_A}{x}+\frac{\Delta_B}{y}\Big).
$$
In finite form, add $n+1$ and replace $x,y$ by $\kappa_A-2,\kappa_B-2$.

*Proof.* We have $S=g_A(b-y)+g_BI_A$, using $I_B+g_B=b-y$. For $T_A$, apply WC with $\phi=\ell$. The top-$g_A$ mass of $\ell$ splits into partners in $I_B$, at most $g_AI_B$, and partners in $\mathrm{Act}_B$. The latter is at most $g_Ag_B+\frac2yW^{\Lambda}_B$ by WC on $B$ (two-stage). So $T_A\le g_A(b-y)+\frac2xW_A+\frac2yW_B^\Lambda$. Similarly $E_B\le g_B\min(r_B,I_A)+\frac2yW_B^I\le g_BI_A+\frac2yW_B^I$. Subtract $S$ and apply Lemma T. ∎

**Lemma I (independent sets; for sparse early activity).** Take $\beta\in(0,1)$ and $\theta_A=\sqrt{2xg_A+g_A^2}/(x+g_A)\le\min\{1,\sqrt{3g_A/x}\}$ (the last bound when $g_A\le x$). Then
$$T_A\ \le\ \frac{2}{1-\beta}g_A\,r_A+\frac{\mu\,\theta_A}{\beta}.$$

*Proof.* Each $\Lambda_v$ is independent. Independent sets in $\mathrm{Act}_A$ have mass at most $\sqrt{k^2-x^2}$, because the non-edge mass is $(k^2-x^2)/2$.

- Vertices $v$ with $|N_U(v)\cap\mathrm{Act}_A|\ge\beta k$ have total mass at most $\mu/(\beta k)$.
- For the remaining $v$, each $u\in\Lambda_v$ has at least $(1-\beta)k$ non-neighbours. Such $u$ have mass at most $(2xg+g^2)/((1-\beta)k)\le2g/(1-\beta)$, and each carries at most $r_A$ live originals. ∎

The same holds on the $B$ side, with live partners restricted to $I_A$.

All of Lemmas W, C, WC, T, P and I are checked in exact finite form on 40,000 random structured states (`lemma_check.py`). The internal graphs include random graphs, cliques with pendants, near-cliques with independent groups, matchings and stars. The holes include unions of random rectangles. Mutated statements fail immediately, which shows the checks have power.

## 3. The four state bounds

Write $\mathrm{Res}=\mathrm{Res}_A+\mathrm{Res}_B$, with $\mathrm{Res}_A=T_A-g_A(b-y)$ and $\mathrm{Res}_B=E_B-g_BI_A$.

| | bound | source |
|---|---|---|
| (α) | $\mathrm{Res}\le2\mu(\Delta_A/x+\Delta_B/y)$ | Lemma P |
| (β) | $\mathrm{Res}_A\le\lambda_Ar_A-g_A(b-y)$; $\mathrm{Res}_B\le\lambda_B\min(r_B,I_A)-g_BI_A$ | Lemma W |
| (γ) | $\mathrm{Res}_A\le g_A(r_A-(b-y))+2r_Ax$; $\mathrm{Res}_B\le2r_By$ | WC, $\sigma\le x^2$ |
| (δ) | $\mathrm{Res}_A\le g_A(4r_A-(b-y))+2\mu\theta_A$ ($\beta=\frac12$), and the $B$ analogue | Lemma I |

**Elimination.** Suppose $s:=b-y\ge8r_A$. Combining (γ) and (δ), then maximising over $g_A$, gives
$$\mathrm{Res}_A\le\min(2\mu\theta_A,2r_Ax)-g_As/2\ \le\ \mu\max\{\sqrt{12r_A/s},\,8r_A/s\}. \tag{2}$$
When $g_A\le x$, use $\theta\le\sqrt{3g/x}$ and $\min(6\mu^2/(xs),2r_Ax)\le\mu\sqrt{12r_A/s}$. When $g_A>x$, either $x\ge4\mu/s$ and the bound is non-positive, or the bound is $2r_Ax<8r_A\mu/s$. The $B$ analogue holds with $s=I_A\ge8r_B$.

## 4. Degenerate paths and regret

Set $\eta_1=a/50$, $\eta_2=2b/5$, $\eta_1'=b/50$ and $\eta_2'=a/2$. A path is **degenerate** if it meets
$$\mathrm{DEG}_A=\{x\ge a-\eta_1,\ y\le b-\eta_2\}\quad\text{or}\quad\mathrm{DEG}_B=\{y\ge b-\eta_1',\ x\le a-\eta_2'\}.$$
These are the paths on which one side is nearly complete while the other lags.

**Lemma R2 (certified regret).** Every degenerate path has $\Phi\le\sup\Phi-c_0$ with $c_0\ge4.01\cdot10^{-5}$, uniformly for $a\in[0.42,0.45]$. ([PATH_REGRET.md](PATH_REGRET.md))

## 5. Theorem M and proof

**Theorem M.** Let $a\in[0.42,0.45]$. Let $H_n\subseteq K_{A_n,B_n}$ with $|A_n|/n\to a$, every missing degree at most $r_0n$ with $r_0=10^{-4}$, and $|M_n|/n^2\to D$. Then for every sequence of chronologies, $\limsup Q_{H_n}(\pi_n)/n^4\le F(a)-D^2/2$.

*Proof.* Take $K=102$ (so $\epsilon=1/50$), $x_e=y_e=Kr_0$ and $\eta_3=1/125$.

**Degenerate paths.** Drop the fill debits in (1). We have $\mathrm{Res}\le T_A+E_B\le k_Ar_A+k_Br_B\le r_0$, so $\int\mathrm{Res}\le r_0(a^2+b^2)/2\le2.6\cdot10^{-5}<c_0$. Lemma R2 then gives (M).

**Non-degenerate paths.** Every state satisfies one of the cases below. Each yields $\mathrm{Res}\le c(x,y)\,\mu$.

*Case 1: $x\ge x_e$, $y\ge y_e$.* Here $\lambda\le(1+\epsilon)g$ on both sides.

- If $b-y\ge2(1+\epsilon)r_0$ and $I_A\ge(1+\epsilon)r_0$, then (β) gives $\mathrm{Res}\le0$.
- If $b-y<2(1+\epsilon)r_0$, the state is near the end of $B$. Non-degeneracy forces $x>a-\eta_2'$, so $g_A\le a-x$ and $g_B\le b-y$. Then (α) gives $c\le2(1+\epsilon)(a-x)/x+4(1+\epsilon)^2r_0/y$.
- If $I_A<(1+\epsilon)r_0$:
  - when $x\le a-\eta_1$, the surplus $-g_A(b-y)/2$ from (β) pays $\mathrm{Res}_B\le\epsilon(1+\epsilon)g_Br_0$ (check C3);
  - when $x>a-\eta_1$, non-degeneracy gives $y>b-\eta_2$, and (α) gives $c\le2(1+\epsilon)(b-y)/y$.

*Case 2: $x<x_e$, $y\ge y_e$.* Non-degeneracy gives $b-y>\eta_1'$.

- If $I_A\ge(1+\epsilon)r_0$, then (2) with (β) gives $c\le c_2$.
- Otherwise $g_A\ge a-x_e-(1+\epsilon)r_0$, and the surplus pays (check C4).

*Case 3: $x\ge x_e$, $y<y_e$.* Non-degeneracy gives $x<a-\eta_1$, and (β) gives $\mathrm{Res}_A\le-g_A(b-y)/2$.

- If $I_A\ge\eta_3$, the $B$ form of (2) gives $c\le c_3$.
- Otherwise $g_A>\eta_1-\eta_3$, and the surplus pays $\mathrm{Res}_B\le2r_0y_e$ (check C5).

*Case 4: $x<x_e$, $y<y_e$.* Apply (2) on both sides, with $c\le c_4$. If $I_A<\eta_3$, the surplus pays (check C6).

**Charging.** Fubini gives $\int c\mu\,d\tau=\int_{\rm fills}C(t_f)$ with $C(t)=\int_0^tc$. Count originals with an active endpoint, subtract the live ones using Lemma W, and minimise the resulting bilinear form over $k_A\ge x$, $k_B\ge y$. This gives
$$\mathrm{Dead}\ge\min\{ab-(a-x)(b-y)-2r_0(x+y),\ ab-2r_0(a+b)\}.$$

Two estimates control $C$:

- Outside the two terminal windows $\{x>a-\eta_1\}$ and $\{b-y<2(1+\epsilon)r_0\}$, $C(t)\le c_s t\le\mathrm{Dead}$ (check C7).
- Inside the windows, the window integrals are bounded by $(1+\epsilon)\eta_2^2$ and $(1+\epsilon)\eta_2'^2$ plus small terms. Non-degeneracy confines the other coordinate. The total is at most $0.217$, against $\mathrm{Dead}\ge0.238$ (check C8).

So every fill pays its charge, and (1) gives (M). ∎

All checks C1–C9 are exact interval-arithmetic inequalities on each $a$-subinterval of width $10^{-3}$. The script verifies 480 of them (`theorem_m_certificate.py`). Explicit values are $c_s\le0.434$ and $C_{\max}\le0.2168\le D_{\rm win}$.

**Finite transfer.** Every lemma holds in finite form with additive $O(n)$ per step. The path functional and the regret DP are continuum comparisons with $O(1/n)$ error. So $Q^*(H)\le n^4(F(a)-D^2/2)+O(n^3)$ uniformly in the class. The constant is not tracked.

## 6. Consequences and sharpness

- **Strict exclusion.** $q(H)\le B_*-D^2/2$ for every such prefix, and $q(H)<B_*$ whenever $D>0$.
- **Curvature form (conditional).** Suppose $-F''\ge K_-$ on $[0.42,0.45]$. Then $F(a)\le B_*-\tfrac{K_-}{2}(a-\alpha_*)^2$. Moving $|a-\alpha_*|n$ vertices across the cut changes the edit by at most $|a-\alpha_*|$, so $D_*\le D+|a-\alpha_*|$. Optimising the split gives $q\le B_*-\frac{K_-}{2(1+K_-)}D_*^2$. As $K_-\to-F''(\alpha_*)$ the constant tends to $0.1598\ldots$, the sharp local coefficient of PR #9. A certified $K_-$ on this interval is not computed here, so this form is CONDITIONAL in the ledger.
- **Sharpness of $1/2$.** Fill-first attains $F(a)-D^2/2-\int|M\cap I_A\times I_B|$. For a rectangle of width $e$ on the first-activated rows, the correction is $O(e\,D^2)$ (PR #8, `RECTANGLE_INTERLEAVING.md`). So no coefficient above $1/2$ is possible.
- **Exact finite companion.** For capped hole patterns on $n\le10$, exact DP gives $Q^*(H)\le Q^*(K_{p,q})-m(m+1)/2$, with equality for every single hole (`scan_caps.py`).
