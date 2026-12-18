# E5 — the residual parameter boxes of the joint structural cover

**Source.** Junqi's joint structural cover on branch `junqi/low-degree-attachment-rigidity` (commit `a8a9e86`), files `workstreams/junqi/JOINT_BUDGETS.md` §4, `cover_joint_budgets.py`, `joint_global.codes.gz` and `joint_focused.codes.gz`.

- The cover's coordinates are $(x,y,h,\sigma,D,P,\kappa)$ for an arbitrary partition $X,Y,E$.
- It leaves **243,932** unresolved closed boxes in the global grid and **57,765** in the focused grid.
- The focused grid pins $h\in[.24007,.24013]$ and $\sigma\in[.007576368,.007636368]$.
- Their verifier is copied unmodified into `e5/` and is replayed first.

**Verdict.**

- **Proved:** 199,763 global boxes and 8,170 focused boxes are excluded rigorously.
- 1,372 global boxes contain the **exact optimal biclique**. No strict score certificate can exist for them.
- 11,896 global boxes and 16,435 focused boxes contain **exactly verified realizable graphs**.
- 36,901 global boxes and 33,160 focused boxes remain unresolved.
- **The global equality $C_*=B_*$ is not affected.** For $h\ge H_0=0.19458$, every certified score bound available here still exceeds $B_*$ by between $5\cdot10^{-7}$ and $1.65\cdot10^{-3}$.

## 1. Final ledger

| Code | Meaning | Global | Focused | Status |
|---|---|---:|---:|---|
| S | every graph in the box has $h\le H_0$, so $q<B_*$ | 184,849 | 0 | PROVED (score) |
| s | the remainder $h\ge H_0$ is rejected by PR #9's rules or by the coupled Mantel rules | 4,818 | 6,609 | PROVED (static) |
| r | every child of a one-level bisection of all 7 axes is rejected | 4,096 | 1,561 | PROVED (static) |
| O | contains $K_{\alpha_*,1-\alpha_*}$ with some partition, for **every** $\alpha_*$ in the certified enclosure | 1,372 | 0 | PROVED (exact interval) — an absolute obstruction |
| R | contains an exactly verified blow-up witness (global: with $h\ge H_0$) | 11,896 | 16,435 | PROVED (exact rationals) — realizable |
| ? | unresolved | 36,901 | 33,160 | OPEN |

The boxes are closed and share faces, so these counts are neither volumes nor numbers of graphs. Ledgers use one character per box, with the same index order as PR #9: `e5/e5_global.codes.gz` and `e5/e5_focused.codes.gz`.

## 2. Score certificate (items 1–2, and item 5)

**Theorem S (PROVED; exact rationals).** Every triangle-free prefix with original density $h\le H_0=9729/50000$ satisfies, under every chronology,
$$
q\ \le\ U(H_0)=0.04372675974233\ldots<0.0437272942214410\le B_* .
$$

**Proof.**

- Use the static envelope integral of LX §2 (Gruslys–Letzter envelope; the global audit's $1/48+\pi/128$ total).
- Bound $\pi\le355/113$.
- Subtract the prefix cap loss $(1/4-h)^2/2$.
- Subtract the late cap $\sum_i[T(u_{i+1})-T(u_i)]\,(E(T(u_{i+1}))-h)_+$ over 2,000 exact rational cells in $u\in[1,2]$.
- The bound is monotone in $h$.
- The threshold $H_0$ is the largest value on the $10^{-5}$ grid with a strict certificate; $0.19459$ fails (`score_static.py`). ∎

**Density cap.** $\sigma+V=h-4h^2$ with $V\ge0$, so $\sigma\ge s$ forces $h\le(1+\sqrt{1-16s})/8$. Hence every box with $\sigma_-\ge H_0-4H_0^2$ also lies under $H_0$.

**Shrinking.** A box with $h_-<H_0<h_+$ is shrunk to $[H_0,h_+]$ and re-tested. PR #9's own interval rules are applied unchanged.

**Coupled Mantel rules (PROVED).** These hold for every triangle-free graph and every partition $X,Y,E$:

- (K) $h-P-(xy-D)\le(x^2+y^2)/4$, maximised over the box intersected with $x+y\le1$;
- (U) $h-P\le(x+y)^2/4$;
- (E) $P\le e-3e^2/4$.

PR #9 bounds $x$ and $y$ separately, so it misses the coupling $x+y\le1$. The example box $x\in[.3125,.34375]$, $y\in[.65625,.6875]$, $D\in[.171875,.1875]$ is rejected by (K) but was left open by PR #9.

**One-level bisection.** Each residual box is split in all seven coordinates, giving 128 closed children at the same integer midpoints, so the children cover the parent. All rules are re-applied to every child.

## 3. Realizable obstructions (item 3)

**Optimal biclique (O).**

- Let $a$ range over the certified enclosure $[0.4325840424700965,\,0.4325840424700966]$.
- Each side of $K_{a,1-a}$ is split into $X/Y/E$ by fractions on a $1/24$ grid.
- For a split with fractions $\alpha_1,\alpha_2,\alpha_3$ of side $A$ and $\beta_1,\beta_2,\beta_3$ of side $B$:
  - $D=\alpha_1\alpha_2+\beta_1\beta_2$;
  - $P=\alpha_3b+\beta_3a-\alpha_3\beta_3$;
  - $\kappa=(\alpha_1\alpha_2\beta_3^2+\beta_1\beta_2\alpha_3^2)/(e^2D)$.
- Exact rational interval arithmetic over the **whole** enclosure shows that each listed box contains the irrational optimum.
- These 1,372 boxes contain graphs with $q=B_*$ exactly. Any strict exclusion of them would be false; only the global theorem can treat them.

**Witnesses (R).**

- A witness is a blow-up of a triangle-free template with rational class weights and a rational partition of every class.
- Its seven coordinates are computed exactly with `Fraction` (`witness.py`). Every containing box is then recorded.
- Discovery used several methods; none of them is part of the proof:
  - random templates;
  - Newton solves that hit prescribed $(h,\sigma)$;
  - an L-BFGS partition optimiser.
- One witness per box is archived, and the replay recomputes everything exactly.

| | Bipartite templates | Nonbipartite templates |
|---|---:|---:|
| Global R | 10,840 | 1,056 |
| Focused R | 16,116 | 319 |

In the focused window every bipartite realization has split $\ge0.4519$, since $\sigma\le D$ and $h+\sigma\le ab$. Its holes are macroscopic.

**Soundness assertions (all pass).**

- No witness and no O-point lies in a box that PR #9 rejected. This independently checks PR #9's cover on about 30,000 realizable points.
- No witness and no O-point lies in a box coded S, s or r. This checks our own rules.
- A witness with $h<H_0$ inside a straddling global box is not counted.

**Unresolved fraction.** The partition optimiser found witnesses for 320 of a stride-12 sample of 2,790 unresolved focused boxes (11.5%). On the global side it found 31 of 3,078 (1.0%). Many unresolved boxes are probably not realizable, but no exclusion is claimed for them.

## 4. Common chronology and dynamic capacity (item 4)

**Lemma B (block-refined common-time capacity; PROVED).**

Setting:

- Fix any partition into blocks $j$ with masses $w_j$ and original degree integrals $F_j$.
- At a suffix state of density $T$, put $\mu=1-2T$ and $B=\mu(1-\mu)$.
- Put $W=(h-\sigma)-\sum_jF_j^2/w_j$.

Then the live original density $\ell$ satisfies
$$
\ell\le R,\qquad (R-S)_+^2\le W(B-R),\qquad S=\max\Big\{\sum_j\tfrac{F_j}{w_j}\mu_j:\ 0\le\mu_j\le w_j-F_j,\ \sum_j\mu_j=\mu\Big\}.
$$

*Proof.*

- Use Cauchy–Schwarz in each block on $(f,m)$, where $m=1-\deg_J/n$ and $m^2\le m(1-f)$.
- Sum over blocks.
- Use $\sum_j\mu_j^2/w_j\ge\mu^2$.
- The single-block case is LIX/LX. ∎

The same time $T$ is used in every block. `block_cap.py` evaluates the resulting per-box score bound exactly: upward square roots, worst-case splits $k_X/k_Y$, $O_{XE}/O_{YE}$ and $r$, a water-filling lower bound on $\sum F_j^2/w_j$, and bisection in $h,x,y,D,P$.

**Outcome (NEGATIVE, computed).**

- At the optimal biclique partition the bound improves the static value only from 0.045366647 to 0.045366385.
- Sampled residual boxes reach below $B_*$ only at isolated interior points. Not one residual box was certified **whole** with up to 12 bisection levels.
- The reason is structural:
  - Moment caps are at least $2h\mu$, which exceeds the envelope $E(T)$ on almost all of $[1/4,1/2]$.
  - The certified chronological losses of LII and its caps are at most $2\cdot10^{-5}$, and apply only for $h\ge.24375$.

The residual excess of the static bound over $B_*$ that a chronological argument must remove:

| $h$ | 0.19458 | 0.2 | 0.21875 | 0.2401 | 0.2454 | 0.25 |
|---|---|---|---|---|---|---|
| $U(h)-B_*$ | $<0$ | $3.2\cdot10^{-4}$ | $1.14\cdot10^{-3}$ | $1.60\cdot10^{-3}$ | $1.64\cdot10^{-3}$ | $1.65\cdot10^{-3}$ |

**OPEN.** A chronological bound that removes this excess on the R and ? boxes with $h\ge H_0$. In the O boxes this is equivalent to the global theorem. In the focused window it is a macroscopic-hole bipartite stability statement at split at least 0.4519. Theorem M covers only caps up to $10^{-4}$ and splits in $[.42,.45]$; the effective local radius of PR #9 is $10^{-10^6}$.

## 5. Files and replay

The directory is `e5/`. Run `python3 -B verify_e5.py` (about 40 s). It:

- replays PR #9's cover;
- re-certifies $H_0$;
- evaluates Lemma B at the biclique;
- rebuilds both E5 ledgers from the archived witnesses, with all soundness assertions, and compares them byte for byte.

The discovery scripts (`search_*.py`, `partition_opt.py`) are not needed for replay.
