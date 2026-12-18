# J1 · An explicit variance exclusion across the intermediate band

For any sequence of triangle-free designated prefixes and arbitrary completions,

    limsup V ≤ 4·10⁻¹¹    implies    limsup q ≤ .043723 < B*.

This is a positive numerical neighborhood of the regular case, independent of the prescribed edit distance, the one-edge triple threshold and the chronology. The two input computations and the pentagon homomorphism theorem are those of [Junqi's regular-prefix proof](../../junqi/global-structural-theory/QUALITATIVE_RIGIDITY.md), here called QR. We use its actual horizon sum and equal-side activity table, with explicit perturbations below. All decimal constants are rational.

## Trimming

The static cap in [HIGH](HIGH.md) suffices for h≤.1945 (use the actual 500-cell sum in the replay). Otherwise put d₀=2h>.389. Eventually V≤4.2·10⁻¹¹. Delete only vertices of degree below d₀−.00065, a mass e≤.0001 by Chebyshev. Normalize the remainder to mass one. Its minimum degree is at least m=d₀−.00075≥.38825. Write d for its mean degree and S for the integral of the positive part of its degree minus d. We have

    d₀ ≤ d ≤ d₀+.000001,    S ≤ .000055.

Indeed write U=1−e. The removed degree integral lies between d₀e−√(Ve) and (d₀−.00065)e. Twice the removed internal mass is at most e². Thus dU² is at least d₀−2(d₀−.00065)e and at most d₀−2d₀e+2√(Ve)+e². The lower estimate uses .0013≥d₀e. The upper gives the stated increment. For S the retained normalized degree is at most the original degree divided by U, so S≤√V/(2U²)+d₀e/U by centering and Cauchy–Schwarz.

Any credited pair with all endpoints retained stays credited in the restricted chronology. Lost pairs involving a deleted vertex on the original edge cost at most d₀e/2. Lost pairs involving a deleted vertex on the event cost at most he. Thus an upper Q for the core gives U⁴Q+.5e in original units. For Q≥.0435 this is at most Q+.327e since U⁴≤1−4e+6e². All these conversions allow vanishing finite-order errors.

## Nonbipartite core

As in QR, Häggkvist's theorem maps this triangle-free core with minimum degree above 3/8 into the pentagon. All five classes occur. The QR calculation with lower degree m gives m≤.4, each part at least 3m−1, and complete blow-up mass at most 1−4m+5m². Hence every cut leaves internal mass at least

    (3m−1)²−(1−4m+5m²)+d/2 = 4m²−2m+d/2.

The crossing fraction is at most c=4−8m since d≥m and 2m−4m²≥0.

At a snapshot let k=dx/2 be live mass, z live support mass, M missing unordered mass, t the vertex missing degree including self, and g live degree. Ignore the vanishing diagonal correction in ∫t=2M. As in QR each live vertex has t≥m and ∫gt≥k+(k−cd/2)₊. The latter follows because every current neighborhood is live-independent, so the live mass inside its complement is at least (k−cd/2)₊. On the support,

    d ∫support t ≥ ∫gt + m(dz−2k) − S,

by integrating (d−g)(t−m), whose negative contribution is at most S. Off the support use dt≥k−S pointwise since every omission set covers the live graph. On all vertices one also has dt≥2k−cd/2−S by the same cut argument. Consequently

    M ≥ max{0, (x−c/2)/2, [(1−m)x+(x−c)₊/2+(m−x/2)z]/2} − S/d.

For positive coefficient of z we have z≥√(2mx)≥x by Mantel. QR's induced-support cut also gives z≥√(2m)x/√(c−1/2+x/2). Indeed with j≥k the original mass inside the support, a neighborhood cut there extended by fair signs crosses at least d/4+max(0,4j²/z²−j/2), using also random signs everywhere. The positive part increases with j. For negative coefficient simply use z≤1.

Thus M≥f(m,c,x)−S/d using precisely QR's horizon integrand. Summing lifetimes by survivor levels as in QR gives

    q_core ≤ d/4−d²/8 − (d/2)∫ f(m,c,x) dx + S/2
           ≤ 347573866907899/8000000000000000 + .153(d−m) + S/2.

The last step uses d≥m, f≥0, the derivative of the baseline on [.388, .5], and the pentagon sum over [.388,.4]. No maximum-degree hypothesis is used.

## Bipartite core

Write a≤b for side masses, b=.5+s. Both original-unit retained side degree sums agree after deleting contacts to removed vertices. The absolute difference in the pre-deletion sums over these two sides is at most d₀e. Subtracting the constant d₀ and applying Cauchy–Schwarz gives 2sUd₀≤d₀e+√V. Thus s≤.000074.

Normalize each part separately to one. The largest missing fraction on either side is at most κ=1−m/b≤.224. The mean missing fraction is κ̄=1−d/(2ab). Hence

    0 ≤ Δ=κ−κ̄=(d−m+2ms)/(2ab) ≤ .00166.

Use QR's activity classes and (5) in the respective side units, with weak threshold κ. The weak live-degree bound uses the missing fraction of any internal neighbor. A strong vertex cannot live because the opposite row would have to miss its entire internal neighborhood. QR's four live bounds (4) hold with an additive Δ each. For a subset of inactive rows the excess over (1−κ) per row integrates to at most Δ since all deficits from the cap are nonnegative and integrate to Δ. For the rectangle subtract at least max(0,κ(u_A+u_B−1)−Δ) by counting holes touching active endpoints. Thus the same table is valid with a single additive Δ per entry.

The prefix and cross fills cost at most (ab)²(1−κ̄²)/2. The internal terms have coefficients a³b and ab³ multiplying the respective normalized clock integrals. All three coefficients are at most (1+2s)²/16. The two internal clocks together have length one. Using QR's equal-side bound for every κ in [0,.224] gives

    q_core ≤ (1+2s)² [52171688000/1198080000000 + (1+.224)Δ/16].

Here (κ²−κ̄²)/2≤.224Δ. In both cases adding .327e gives an upper below .043723. The result controls every admissible order. It gives no conclusion about the optimum for arbitrary larger variance.
