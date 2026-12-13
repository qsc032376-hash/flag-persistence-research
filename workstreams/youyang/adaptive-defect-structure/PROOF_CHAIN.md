# J4 — integrating the proof chain

**Status.**

| Result | Status |
|---|---|
| J4.1 | PROVED, given the PR #9 local theorem and the PR #18 annular row |
| Finite-size ledger | PROVED where the cited finite inputs are stated |
| Dependency chain | machine-checked: 25 nodes; pinned sources exist; graph acyclic; 7 replays pass |
| $C_*=B_*$ and stability | still OPEN; each reduces to one named far-set statement |

## 1. Splicing mesoscopic rigidity and macroscopic separation

**Theorem J4.1.** For every triangle-free marked law $W$ (designated prefix limit):
$$
\sigma(W)\le D_*(W)^2/250\quad\Longrightarrow\quad V_W\le B_*-D_*(W)^2/10 .
$$
If in addition $h\ge.1945$, the hypothesis $\sigma\le D_*^2/170$ suffices.

*Proof.*

- **Case $D_*\le d=10^{-1000000}$.** The effective local theorem (PR #9, no $\sigma$ hypothesis) gives $V_W\le B_*-c_1D_*^2$ with $c_1=0.1598\ldots>1/10$.
- **Case $D_*>d$.** Apply PR #18's annular row with $\rho=D_*\le1/2$. Its loss coefficient is at least $k(1-3/500)^2-C(0)/250=190753283/1875000000>1/10$.
- The two regimes overlap at $D_*=d$, so there is no seam. ∎

The arithmetic and the notation (same $\sigma=h-\mathbb Ef^2$, same unordered masses, same prescribed-size $D_*$) are checked in `j4/interface_check.py`.

**Betti form.** Through PR #9 (3) and J3.3:
$$
\limsup\{P/n^4+u_n^2+\tfrac1{10}D_n(H_f)^2\,\mathbf 1[\sigma_n\le D_n^2/250]\}\le B_* .
$$

**Map of the far region.** Coordinates are $(h,\sigma,D_*)$ of a candidate law $V_W\ge B_*$.

| Region | Excluded by | Status |
|---|---|---|
| $h\le0.19458$ | static certificate (E5, exact) | PROVED |
| $h\notin(.1945,.249935)$ or the band inequality fails | linear cut comparison (PR #9, E6) | PROVED |
| $\sigma\ge.041073$ | LXII moment integral | PROVED (inherited) |
| $D_*\le10^{-1000000}$ | effective local rigidity (PR #9) | PROVED |
| $\sigma\le D_*^2/250$ (or $/170$ when $h\ge.1945$) | **J4.1** | PROVED given PR #18 |
| two-patch and Focus centres, capped cubic loss | J1 midscale (PR #17) | PROVED, partial |
| E5 / E6 boxes | outer ledgers (PR #10 E5, PR #9 E6) | PROVED exclusions, open residual |
| $\{D_*>d,\ D_*^2/170<\sigma<.041073,\ .19458<h<.249935\}$ intersected with PR #18 (1)–(2) | — | **OPEN** |

The open set is the single missing input:

- **O1:** $V_W\le B_*$ on it. This gives $C_*=B_*$.
- **O2:** a strict gap on it. This gives stability and Betti entry for every near-optimal order.

PR #18 (1) also shows that on this set $D_*\le3\sigma+g(T)$ with $T^2\le C(h)\sigma/k$. So the open set is an annulus in which distance and one-edge-triple density are polynomially comparable: $D_*^2/170<\sigma$ and $D_*\lesssim11.3\sqrt\sigma$.

## 2. Continuous parameters and finite size

Values from `j4/finite_budget.py`, exact rationals except where noted.

| Link | Finite correction | Effective from |
|---|---|---|
| Static certificate ($h\le H_0$) | $Q/n^4\le U(h)+3/(8n)+5/(8n^2)$, using the Gruslys–Letzter Theorem 2 allowance $3/(2n)$ | $Q^*<B_*n^4$ for $n\ge701{,}620$; $Q^*<\max_pT(p,n-p)$ for $n\ge6{,}314{,}560$ |
| Betti sampling transfer | $Nn(s+3b)/n^4\approx2/\sqrt n$ | error $<10^{-3}$ for $n\ge4{,}000{,}499$; $<10^{-5}$ for $n\ge4.0\cdot10^{10}$ |
| Effective local rigidity | $3/n$, valid for $n\ge2\cdot10^{1000000}$ | astronomical |
| J1 estimate (1) | $+1/(8n^2)$, plus the split-curvature input $\lvert T-n^4F\rvert\le3n^3$ | as its inputs |
| Finite sampling penalty | $c(D-8\eta)^2/49$, error $O(n^{-1/2})+\tfrac12e^{-d^2/(8\eta)}$ | as stated in PR #9 |
| J3.1 / J3.2 inversion penalty | none | every $n$, every field |
| PR #9 / E5 box rules other than S | none (identities and Mantel bounds) | every finite triangle-free graph |

So every exclusion away from the local radius transfers to finite $n$ in the millions. The local quadratic gap itself does not transfer below $n\approx10^{2000000}$.

## 3. Exact certificates and the complete dependency chain

`j4/proof_chain.json` lists 25 nodes. Each node records its statement, its status, the pinned commit and path of its source (PR #3, #5, #6, #9, #10, #17, #18 and the LXII archive on `main`), its dependencies and, where available, a replay command.

`j4/check_chain.py --replay`:

- fetches pinned branches when needed;
- asserts every pinned source exists;
- checks that the graph is closed and acyclic;
- reports each target's open and conditional ancestors;
- runs seven replays in clean exports of their pinned commits:
  - PR #9 `certify_constant.py`, `verify_effective_radius.py` and `e6-joint/verify.py`;
  - PR #18 `verify.py`;
  - this branch's `score_static.py`, `verify_e5.py` and `inversion_penalty_check.py`.

Output (`j4/check_chain.log`):

- **T1 ($C_*=B_*$):** open ancestor **O1**; conditional ancestors A13 (PR #18, unmerged) and A14 (J4.1).
- **T2 (stability / Betti entry):** open ancestors **O1, O2**; conditional ancestors A13, A14, A16, A17.

All other ancestors are proved, and those with numerical content are replayed.

**Caveats.**

- PR #18 is an unmerged contribution. Its algebra is replayed, but its analytic proof has had no independent review here.
- The LXII input is an archived phase result that is cited, not re-run.
- No Lean formalisation is claimed.
