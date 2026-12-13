# J1 · Strict exclusion inside the intermediate band

Use the [J1 notation](README.md) for asymptotic designated lifetime, with arbitrary completions of a triangle-free prefix. Set s = D_* and k = .2116. This argument needs no local or macroscopic separation assumption.

| Lower bound on h | N for loss at least .1s² | N for strictly positive loss at s>0 |
|---:|---:|---:|
| 0 | 129 | 68 |
| .1945 | 86 | 45 |
| .24 | 76 | 40 |

Each column applies when σ ≤ s²/N. In the last column the loss is at least .0002s². These are sufficient conditions. In particular the larger interval made available by dropping the .1 requirement still has a uniform quadratic certificate.

## 1. A smaller error on every cut

For any cut of masses a,b let i be internal original mass and D original cross omissions. Then

    q ≤ F(min(a,b)) + (1−h)i/2 − D²/2 + C(a²+b²)D,       (4)
    C = 16/3 + π/2 < 6.905.

This improves the [shortened-path comparison](../../junqi/e6-joint/LINEAR.md). The own-side weight and internal demotion are from [the J1 midscale checkpoint](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-1/HIGH_DENSITY.md). The change is to pay opposite-side errors with the exact primitive of pooling on the earlier ranks. We keep the two orientations separate.

Demote internal originals to the very first suffix slots. Triangle-freeness of the original prefix means crossing originals survive those slots. Thus demotion costs at most i²/2 + i(1/2−h) ≤ (1−h)i/2, including the lost prefix credit. The modified prefix and all cross fills contribute at most (ab)²/2−D²/2. Empty sides now follow directly. D=0 follows from the biclique optimum. Assume a,b,D positive.

On an A-internal move use radii x,y with installed internal masses x²/2,y²/2. Live crossing mass satisfies

    ℓ ≤ γ(x)aD/x + min{(a−x)b, (a−x)(b−y)+2bD/y},
    γ(x)=1+√((a−x)/(a+x)).

Use the first alternative at y=0. Indeed assign weight min(1,γ(x)d/x) to internal degree d on A. If saturated mass t<x, the unsaturated degree sum is at least both (x²−t²)/2 and x²−at. The first gives total weight ≥x for t≥a−√(a²−x²), the second for smaller t, by linearity in t and equality at the switch. On B use the analogous weight with factor 2, or zero. For each crossing live pair all internal neighbors at one endpoint are missing across from the other endpoint. Summing weighted live incidences gives the two error terms, and the product of the two unweighted remainders bounds the rest. The bound decreases in the moving radius, so post-event rewards can be integrated over their own slots. Integrating the own error against x dx costs at most (π/2)a²D, by x=a cos θ.

## 2. Choosing how much of the opposite clock to skip

For A moves define G=3b²/16. Choose the length κ of B clock to skip as follows.

* If a²/4 ≤ G, take κ=0.
* Otherwise let u₀ be the smaller root of u(a−u)=G and take κ=bD/u₀.

Choose the A skip by interchanging sides. Skip the first prescribed mass of each internal clock, or all if insufficient. The B skip costs at most abκ, assigned to the A estimate. On retained moves use shifted radii X,Y, where Y=√max(0,y²−2κ) and X uses the other skip. Thus x dx=X dX on retained A moves. Append unused radii to reach a,b with nonnegative reference score.

At a retained A move put u=a−X and w=Xu. After paying the own term, replace a−x by the larger u. Relative to the reference (a−X)(b−Y), excess per dX is at most

    E = min{ wY, 2bDX/y − w(y−Y) }.

At Y=0 the first alternative suffices. We claim, for Y>0,

    E ≤ GY,     E ≤ P(X)/Y,
    P(X) = 2bDX                           if κ=0,
           2bDX max(0,1−u/(2u₀))         otherwise.

For the first claim only w>G requires proof. Then X<a−u₀=G/u₀, so 2bDX ≤ 2κG ≤ y²G. Use the second alternative and w≥G. For the other claim use y−Y=2κ/(y+Y)≥κ/y, then y≥Y. A negative numerator gives a nonpositive upper bound directly.

## 3. Paying the residual once

In the reference double integral over rank pairs (X,Y'), an earlier B rank earns Y'(b−Y'), and an earlier A rank earns X(a−X). Replacing each by its pooled value (constant 3b²/16 through 3b/4 on B, unchanged thereafter, and similarly on A) gives the following exact increase per dX from the earlier B ranks alone:

    S(Y) = ∫₀^Y [pooled_B(t)−t(b−t)] dt
         = Y max(0,3b/4−Y)²/3 ≥ GY−bY²/2.

The other orientation supplies its own increase per dY. Each pair belongs to exactly one orientation. An appended move can only contribute nonnegative pooling slack after summing its earlier ranks. The pooled reference is bounded by integrating the larger pooled value at every pair, giving F minus prefix by the [pooled path identity](../../junqi/second-order-rigidity/CORE_ORDER_STABILITY.md).

If E≤0 or Y=0 there is no excess to pay. Otherwise S≥0 and S≥GY−bY²/2 imply

    E−S ≤ E min(1,bY/(2G)) ≤ bP(X)/(2G).

Indeed for bY/(2G)≤1 use E≤GY. With zero skip this integrates to at most (8/3)a²D. With positive skip, add abκ and integrate using 2u₀≤a. The total is at most

    abκ + (16/3)D ∫₀^{2u₀} (a−u)(1−u/(2u₀)) du
    = (16/3)D [a(a−u₀)+au₀−2u₀²/3]
    ≤ (16/3)a²D.

Here b²=16u₀(a−u₀)/3. Adding the own costs and interchanging sides proves (4). The rank integrals also apply to partial skipped slots. The finite prefix diagonal correction vanishes in the limit.

## 4. Consequences for the intermediate region

Average (4) over neighborhood cuts as in [J1 §1](README.md). For C₀=6.905 the resulting inequality is

    B*−q ≥ k max{ |√(1/4−h−σ)−γ|, g⁻¹((s−3σ)₊) }²
           − [C₀(2−7h/2)+(1−h)/2]σ + (2+9C₀/2)σ²,       (5)

where γ=1/2−α_* and g(t)=t(1−t) on [0,1/2]. The inverse argument lies in [0,1/4] by the pivot proof. If σ≤s²/N with N≥3 then s−3σ≥g(s), so the maximum is at least s. Here s≤1/2 by the sum of the two edge masses. Substitute the lower density endpoints to obtain the table.

The earlier static cap for h≤.1945 in [HIGH.md](HIGH.md) supplies a fixed gap there at every σ. Thus for positive s the only possible benchmark-reaching limits have h>.1945 and

    s²/45 < σ < .040900,     with s²/40 < σ if h≥.24,

as well as the restrictions of (5). No claim is made that a point satisfying these necessary conditions is realizable.
