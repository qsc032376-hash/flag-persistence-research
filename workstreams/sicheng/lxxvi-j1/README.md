# LXXVI-J1 · Mesoscopic structural rigidity

This note concerns triangle-free designated originals, any exceptional population and every chronological completion. It is independent of the C5 interpolation phase with the same Roman numeral. The comparison inputs are [PR #9, linear cut comparison (1)](../../junqi/e6-joint/LINEAR.md) and [split curvature, Theorem 1](../../junqi/effective-local-radius/SPLIT_CURVATURE.md), both at 7c808e7b14b8a871d38a402dc5da35abd0d16cc6. No local radius is assumed.

Use unordered masses with denominators $n^2,n^3$ for edges and triples. Let $h$ be original mass, $f$ normalized degree, $V$ its variance, $\sigma=h-4h^2-V$ the one-edge triple mass, $\delta=1/4-h$. Put $\gamma=1/2-\alpha_*$ for the optimal biclique split. Let $D_*$ be actual symmetric-difference distance to the prescribed biclique family. Use equal-block blow-ups to allow fractional cuts. In finite graphs a target rounded to the nearest integer changes the relevant side correction by at most $1/(2n)$. Write $q$ for designated lifetime divided by $n^4$.

## 1. A joint distance and moment estimate

Set $s=\sqrt{\delta-\sigma}$, $g(z)=z(1-z)$ and $k=529/2500$. Define

$$
 m=\max\{|s-\gamma|,\ (D_*-3\sigma)_+\},\qquad
 C(h)=161/6-553h/12.
$$

Then, in the limit,

$$
 q\le B_*-k m^2+C(h)\sigma-\tfrac{245}{4}\sigma^2. \tag{1}
$$

In fact the distance term inside the maximum can be increased to
$g^{-1}((D_*-3\sigma)_+)$ on the increasing branch. The argument always lies in $[0,1/4]$. At finite order add $1/(8n^2)$ to the score upper bound and subtract the rounding allowance inside the positive part if using a rounded target.

**Proof.** Pivot at a uniform vertex. Its neighborhood is independent. Write $i$ for internal original mass and $D$ for missing cross mass. The crossing mass averages to the second degree moment by counting two-step walks. Thus $E i=\sigma$, $E D=2\sigma$, $E(i+D)=3\sigma$ and $f(1-f)=h+D-i$. The triple identity follows by summing $1-f(u)-f(v)$ over original edges. For $t=||f-1/2|-\gamma|$, the split curvature theorem gives loss at least $kt^2$. The reverse triangle inequality gives $E t^2\ge(s-\gamma)^2$.

Moving mass $t$ from the larger-than-target part to the other toggles exactly $g(t)$ unordered mass. Thus $D_*\le i+D+g(t)$. Average and use concavity of $g$ and $E t\le\sqrt{E t^2}\le1/2$. This proves both distance assertions. All pivots compare with the same actual score.

In the linear cut comparison retain the split factor instead of bounding it by one. Its exact average is

$$
 E[(1-2f(1-f))D]=2(1-2h)\sigma+\tfrac12 E i^2-2E(D-i/2)^2.
$$

Since $0\le i\le h$, this is at most $(2-7h/2)\sigma-9\sigma^2/2$. The remaining terms contribute $E(i/2-D^2/2)\le\sigma/2-2\sigma^2$. Multiplication by $79/6$ on the split term gives (1). The finite correction follows from crossing mass at most $1/4$. The same proof applies by limits to the marked model of PR #9. For cut convergence the prescribed-size cost is continuous since each cut integral changes uniformly by at most the cut norm per rectangle, and relabeling preserves the family of cuts.

## 2. Score-free localization and a converse

Put $z=|\sqrt\delta-\gamma|$. For $\delta>0$,

$$
 \max\{\sigma,|h-\alpha_*(1-\alpha_*)|,g(z)-R\}
 \le D_*\le g(z)+R,\qquad R=3\sigma(1+1/\sqrt\delta). \tag{2}
$$

For each pivot the exact distance from its complete cut to the target family is $g(t)$. Indeed after complementing one side if needed the symmetric difference of the side sets has mass at most half and at least $t$, and nested sets attain $t$. The triangle inequality gives $|D_*-g(t)|\le i+D$. Choose a pivot with $i+D\le3\sigma$. Then $|(f-1/2)^2-\delta|=|i-D|\le3\sigma$. Divide by the sum of square roots and use the 1-Lipschitz property of $g$. The other lower bounds count changed triples and edge mass. At $\delta=0$ one has $V=\sigma=0$ and $D_*=g(\gamma)$. Formula (2) is exact for every complete split. In particular no universal positive lower bound on $\sigma$ in terms of $D_*>0$ alone is possible.

## 3. Explicit annular exclusion

For $0<\rho\le1/2$ and $D_*\ge\rho$, each row implies $q\le B_*-\rho^2/10$ in the limit.

| Lower bound on h | Upper bound on σ |
|---:|---:|
| 0 | ρ²/250 |
| .1945 | ρ²/170 |
| .24 | ρ²/150 |

Indeed for denominator $N$ the guaranteed loss divided by $\rho^2$ is at least $k(1-3/(2N))^2-C(h)/N$. The exact checks are in verify.py. The first row extends the sufficient cutoff $\rho^2/1000$ in PR #9 by a factor of four. Taking $\rho=D_*$ gives a pointwise quadratic gap since the empty and target edge masses sum to at most half.

For a near competitor $q\ge B_*-\varepsilon$ define $T^2=(\varepsilon+C(h)\sigma-245\sigma^2/4)/k$. Necessarily $T^2\ge0$, $D_*\le3\sigma+g(\min(T,1/2))$ and $|\sqrt{1/4-2h+4h^2+V}-\gamma|\le T$. Here $T$ denotes the nonnegative root. For any supplied local radius $d$, if $\varepsilon<d^2/10$ and $\sigma\le d^2/N$ under the corresponding row, entry $D_*<d$ follows. This statement needs no macroscopic hypothesis.

## 4. Stronger intermediate exclusions and residual

The [rank-integral comparison](MIDDLE.md) improves the cut coefficient from 79/6 to below 6.905. For s=D_*>0, the table gives denominators N for the condition σ≤s²/N. The first column of denominators retains a loss of .1s². The second guarantees a loss of .0002s².

| Lower bound on h | N for .1s² | N for .0002s² |
|---:|---:|---:|
| 0 | 129 | 68 |
| .1945 | 86 | 45 |
| .24 | 76 | 40 |

The [variance certificate](VARIANCE.md) gives limsup q≤.043723 for limsup V≤4·10⁻¹¹. The static comparison gives the same bound at h≤.1945. The [paired endpoint certificate](HIGH.md) gives limsup q≤.04372723430891784 for liminf σ≥.040900. These statements impose no local-radius or maximizing hypothesis.

A limit reaching the benchmark at positive distance must therefore satisfy all of

    h > .1945,     V = h−4h²−σ > 4·10⁻¹¹,
    s²/45 < σ < .040900,    and σ > s²/40 when h≥.24,

together with (2) and (5) in the respective notes. On an annulus s≥d>0 the excluded cases give a uniform gap at least min(.0002d², .000000059). This leaves a nonempty parameter region on which no general gap is established here. A macroscopic separation theorem, Betti transfer and a change in the local radius are outside these results.

## Reproduction

Run `python3 -S verify.py` with assertions enabled. This checks the rational constants, the pivot identities and prescribed-size edit geometry on all labeled triangle-free graphs through six vertices. The finite test uses every integer target size. It checks the new algebra, without recomputing PR #9's chronology theorem.

Run `python3 -S verify_middle.py` for the intermediate constants, rank tests and both QR input replays. The script uses the C++17 equal-side routine and the Python pentagon routine in the pinned PR #9 tree. For the upper tail run `python3 -S replay_high.py --sanitize` as detailed in HIGH.md.


## Central research dispatch — J1-20261213-14-S

Status: DISPATCHED; acknowledgement and execution not yet confirmed. Shared active node: LXXVI-J1 residual annular exclusion. Shared pinned comparison input: 7c808e7b14b8a871d38a402dc5da35abd0d16cc6 (PR #9 comparison inputs, not a claim that all branch HEADs coincide). Also use PR #18 and PR #9 J1.2/J1.3, recording exact fetched revisions before research. Preserve existing work; if an active task conflicts, report and coordinate rather than overwrite it.

Task: Derive a joint structural and chronological loss inequality on the residual annulus; integrate the four outputs.

Common domain: triangle-free designated originals, arbitrary completion, unordered normalized masses, s=D_*>0, h>0.1945, V>4e-11, s^2/9<sigma<0.040900, subject to auditing the cited exclusions. Goal: rigorous positive gap below B_* on each fixed positive-distance annulus. Deliver explicit hypotheses, proof or counterexample, dependencies, exact constants, replay commands and actual logs; distinguish conditional and verified results. Commit substantive results normally on the authorized research branch and update the PR; no force push or automatic main merge. Sicheng integrates, Junrui and Youyang independently audit. Do not declare J1 closed without integrated proof. Acknowledge this task ID and record the actual working HEAD.
