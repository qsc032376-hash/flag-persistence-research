# Late holes, exact remainders and signed regret: what holds and what blocks

This round set three targets:

1. control of late holes at vertices of macroscopic missing degree;
2. a remainder estimate that is exact to third order;
3. signed regret control on degenerate paths.

Together they would remove the caps from Theorem M near $\alpha_*$ and prove AFC there. **None is achieved in full.** Below: two results that hold (one proved, one with a proof sketch), one new structural fact that changes what a proof must look like, and the precise obstructions. AFC and AFC$_\alpha$ are defined in [AFC_DISPROOF.md](AFC_DISPROOF.md); Theorems N and N′ are in [ACTIVATION_RESPECTING.md](ACTIVATION_RESPECTING.md).

## E. AFC is attained exactly, so any proof must be lossless (PROVED — ANALYTICAL, finite)

**Proposition E (equality characterisation).** For an activation-respecting chronology, Theorem N is an identity:
$$Q_H(\pi)=\mathrm{AFC}-\Big[\sum\mathrm{Dead}+\sum_{\rm int}\big(|M\cap I_A\times I_B|+S\big)+\mathrm{Reg}\Big],$$
with every bracketed term nonnegative. So $Q_H(\pi)=\mathrm{AFC}$ if and only if all four terms vanish:

- every fill happens while no original is dead;
- no hole joins two isolated vertices at any internal step;
- the internal graphs are nested cliques;
- the internal order is lattice-optimal.

**Equality family.** Let $H=K_{p,q}\setminus(X\times Y)$ with $|Y|\le2$ and $X$ arbitrary. Suppose some lattice-optimal path starts with a $B$ edge; that is the case in every instance computed here (all have $p<q$). Fill all holes first. Then grow nested cliques along that path, with $Y$ as the first $B$ edge. All four terms vanish, so
$$Q^*(H)\ \ge\ Q^*(K_{p,q})-\tfrac{m(m+1)}2 ,$$
the AFC value, exactly.

Exact replays (`equality_family.log`) cover $n=12,\dots,52$ at aspect $0.4326$:

- **48 of 48** instances with $|Y|\le2$ attain the AFC value exactly;
- with $|Y|=3$, fill-first is lower by exactly $|X|$. That is $\sum|M\cap I\times I|$: the third $Y$ vertex stays isolated for one internal step.

**Consequence.** If AFC$_\alpha$ is true, it is **sharp at finite $n$** on an explicit family that includes PR #7's nonclone shape. A proof cannot lose even an $O(1)$ amount in these cases.

- In the continuum, the remainder is exactly the identity term $\int|M\cap I\times I|+\int S+\mathrm{Reg}+\sum\mathrm{Dead}-\int(T_A+E_B)$.
- Its fill-first part reproduces PR #8's $\tfrac12\int r^2d^\downarrow(r)\,dr$ and PR #7's $De^2/6$.
- So "exact to third order" is available exactly, as an identity. What is missing is a **lower bound on the remainder over arbitrary chronologies** that is exact on this family.

## O1. One-sided control of late holes at macroscopic-degree vertices (PROVED — proof sketch from audited lemmas)

Let $r_A$ be the largest number of **late** holes at an active $A$ vertex. Let $s=b-y\ge8r_A$. Then for every state,
$$
T_A-g_A(b-y)\ \le\ \mu_A^{\rm late}\cdot\max\Big\{\sqrt{12r_A/s},\ 8r_A/s\Big\},
$$
**with no condition at all on the missing degrees of $B$ vertices**. They may be macroscopic, as in PR #7's nonclone with $|N_M(v)|=n/8$.

*Proof.*

- Combine the weighted-capacity bound (γ) with the independent-set bound (δ) and maximise over $g_A$, as in MULTI_RECTANGLE §3, (2).
- Neither (γ) nor (δ) uses $r_B$: the independence of $\Lambda_v$ and the bound $\alpha\le\sqrt{2xg+g^2}$ hold however large $N_U(v)$ is.
- The $\mu$ that appears counts only holes $(w,v)$ with $w$ active.

The finite forms of (γ) and (δ) are among the 40,000 audited states of `lemma_check.py`. ∎

So late holes at macroscopic-degree $B$ vertices that shield $A$-side originals are controlled, with a bounded coefficient. This is item 1 on the $A$ side.

## Where it breaks

**B1. The $B$ side of item 1.** The mirror image of O1 needs $I_A\ge8r_B$, which fails once $r_B\ge a/8$. Within the current tools the alternatives are:

- (β) gives the non-$\mu$ bound $\epsilon\,g_BI_A$ with $\epsilon=2r_A/(y-2r_A)$;
- Lemma P gives $2(1+\epsilon)\mu\,g_B/y$.

Both are fine except at the very start of $B$'s growth ($y\lesssim Kr_A$). There, the first gives a non-$\mu$ term of order $Kab\,r_A^2$. That term is not zero along the optimal path, so it cannot be paid by regret. The second gives a charge rate of up to $2b$ per unit of $y$-progress, against a debit rate of only about $a$.

The missing estimate is a version of Lemma I whose factor $2/(1-\beta)$ is replaced by $1+o(1)$ when $g_B\ll y$. The non-edge counting in Lemma I double-counts non-edges between $Z$ and the rest. The construction "clique plus $z$ vertices attached to a $\beta$-fraction" shows that the true size is $|Z|\approx g/(1-\beta)$, not $2g/(1-\beta)$. Closing this factor-2 gap is the concrete next lemma (OPEN).

**B2. Signed regret (item 3).** The refined bounds show that, on degenerate paths, the non-$\mu$ residual is only $O(r^2)+O(r\eta_1/K)$; the rest is proportional to $\mu$. But the $\mu$ part cannot be routed anywhere useful:

- **To the fills:** this needs $(1+\epsilon)a^2+c_s(a^2+b^2)/2$ to fit under the debit of about $ab$. The margin $a(b-a)$ is only about $0.045$ at $a=0.45$, so $c_s\le0.16$ and $r\lesssim1.4\cdot10^{-5}$.
- **To the regret, via $\mu\le D\le ar$:** this costs about $ar\int c\approx0.13r$, essentially the crude bound $0.127r$ that is already used.

The binding constraints of Theorem M are the window-charging margin (check C8) and the regret (check C9) **jointly**. Signed regret control alone would raise the caps by at most a small constant factor. Removing the caps requires the B1 lemma, which lowers $c_s$, together with a fill-debit accounting that does not lose the margin $a(b-a)$. This estimate is analytical, not certified.

**B3. Third-order lower bound on the remainder.** By Proposition E, the target is
$$\inf_\pi\Big[\sum\mathrm{Dead}+\int(|M\cap I\times I|+S)+\mathrm{Reg}-\int(T_A+E_B)\Big]\ \ge\ 0 .$$
For activation-respecting chronologies this holds trivially (Theorem N). In general, late holes ($T_A+E_B>0$) must be paid. On the equality family the payment must be exact, because every other term is zero there. That is precisely what B1 and B2 do not yet achieve.

## Evidence for AFC$_\alpha$ on the tightest families

`tight_family_search.cpp` runs 28 targeted searches at aspect $0.4326$ with $n=16$–$40$, using late-hole seeds and fill-delaying moves:

- PR #7 nonclone shapes ($S\times E$, $|S|=n/8$);
- two-type corners;
- nested rectangles.

It found **no violation** (`tight_family_search.log`). Equality is attained exactly in 18 of them, all with one side of the rectangle at most 2. The same machinery finds violations at skew aspect.

## Status

| status | statement |
|---|---|
| PROVED | Proposition E and the exact equality family: AFC is sharp at finite $n$ near $\alpha_*$ |
| PROVED (proof sketch from audited lemmas) | O1: one-sided late-hole control, with $B$ missing degrees unrestricted |
| RESOLVED (single state) | B1: see [TWO_SIDED_CAPACITY.md](TWO_SIDED_CAPACITY.md). The optimal two-sided bound is a geometric mean, sharp; the time integration is open. |
| OPEN | B2: debit accounting without losing the margin $a(b-a)$ |
| OPEN | B3: a lossless lower bound on the remainder for late-hole chronologies; AFC$_\alpha$; cap-free Theorem M |
| EVIDENCE | 28 targeted searches near $\alpha_*$: no violation, equality in 18 |
