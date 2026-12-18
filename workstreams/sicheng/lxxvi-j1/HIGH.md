# J1 · An unconditional high-defect exclusion by paired endpoint costs

For any sequence of triangle-free designated prefixes and arbitrary completions,

    liminf σ ≥ .040900    implies    limsup q ≤ 14823532430723144051/339000000000000000000
                                             < .0437272942214410 ≤ B*.

Here σ counts unordered induced one-edge triples divided by n³. This lowers the [LXII §3](../../../lean/FlagPersistenceLean-LXII/README-LXII.md) sufficient cutoff .041074. No split, prescribed edit distance, local theorem or maximizing hypothesis is imposed. The proof uses the [audited static comparison](../../junqi/global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md) and the restricted benchmark. This is a bound on designated lifetimes.

## A paired constraint

In a suffix snapshot J of edge mass T let f be original degree, m one minus current degree (including the diagonal omission), and g live original degree, all divided by n. Allow a common thinning factor on the live edges. Write h for original mass, L for thinned live mass, μ=1−2T and V=h−4h²−σ for the variance of f. Thus E g=2L. For every live edge uv the two current open neighborhoods are disjoint, so m(u)+m(v)≥1. The complement of every current open neighborhood covers all live edges, since an uncovered live edge would have a witness.

Fix any common lower bound z≤min m with 0≤z<1/2. Choose a vertex attaining min m and let C be the complement of its open neighborhood, of mass r=min m. Take λ>0, a center c, and 0≤p≤1. For x≥z define

    A(x,b) = inf over 0<d≤1−x of [x−z+b+λ(d−c)²]/d.
    K = inf over z≤x≤1/2 of min{ A(x,p)+A(1−x,0), A(x,0)+A(1−x,p) }.

Then

    L K ≤ μ−z+pr + λ[V+(2h−c)²].                             (3)

Indeed the nonnegative vertex cost m−z+p·1_C+λ(f−c)² dominates g A(m,p·1_C) wherever g>0, since g≤f≤1−m. A is increasing in x by restriction of its domain and increase of the numerator. Sort the endpoints of a live edge by m. Their values dominate x and 1−x for x the lesser of the first value and 1/2. At least one endpoint belongs to C. Thus the two charges sum to at least K. Summation over unordered live edges proves the bound with right side μ−z+pr+λ[V+(2h−c)²].

For reproduction, put B=x−z+b+λc². The minimum defining A occurs at the lesser of 1−x and √(B/λ). In the interior the value is 2√(λB)−2λc. The code implements b by subtracting it from z in this scalar formula only. It rounds the value down. For an interval [x,x+Δ] in the infimum defining K, use A at x on the first side and at 1−x−Δ on the second. Take the smaller orientation, then the least bound over intervals. This handles the full continuum without assuming the minimum is a grid point.

## Other snapshot inequalities

Every current omission set covers the live graph and therefore has f integral at least L. By Cauchy–Schwarz,

    L ≤ 2h m + √(V m(1−m)).

Consequently every m is at least the smaller root

    z₀ = [4hL+V−√(V²+4VL(2h−L))]/[2(4h²+V)].

Use this only for h>0. Also E(gm)≥L by summing the live-edge inequality. Since f≥g, E(fm)≥R=L+2z₀(h−L). Apply m≥z₀ to the nonnegative inserted degree 1−m−f. Expanding m² gives Var(m)≤μ(1−μ)−R−z₀(1−μ−2h). This upper bound must be nonnegative and its product with V must dominate the square of the positive part of R−2hμ by Cauchy–Schwarz. These are the [LXI](../../../lean/FlagPersistenceLean-LXI/README-LXI.md) tests.

## Continuous coverage

For σ at least .040899 the variance is at most h−4h²−.040899. From h=.1945 onward use consecutive closed cells of width .000002 until the upper variance becomes negative. It is decreasing throughout. Use the left endpoint for this variance bound and the right endpoint for h in the cover inequality, relaxing both terms, so the resulting smaller root is a lower bound. In R only use the positive part of the lower h minus L. For the inserted degree use the positive part of 1−μ_upper−2h_upper. Bound the mean square about c by V_upper plus the larger squared endpoint deviation. The limiting hypothesis gives the finite σ condition eventually.

When the lower root rounded down is at least .3, cover all possible r from its grid floor up through μ_upper by intervals [z,z+Δ] of length Δ=.0001, with the last left endpoint at most .4999. Here μ≤.5. Use (3) with **z at the lower endpoint and pr bounded by p(z+Δ)**. A rejection with price zero holds for every larger r as well, since the same z remains a common lower bound. A positive-price rejection discards only that interval. Each interval must fail at least one of the 30 parameter choices in high.cpp before (3) rejects L. Below .3 omit this additional test. All tests hold under common thinning of the live edges. Rejection at L thus excludes larger actual masses, regardless of whether the implementation's relaxed predicates are monotone.

For clarity the static input is the Gruslys–Letzter comparison as derived in the linked audit. Above time 1/4 it has the parametrization

    T(u)=(u⁴−u²+2u)/(2(1+u²)²),    E(u)=u/(1+u²)²,    u≥1.

T increases and E decreases. The integral including the initial triangle of area 1/32 is 1/48+π/128. Subtract (1/4−h_upper)²/2 for the prefix cap. On [1,2] take 7000 equal u intervals. The left endpoint bounds μ and μ(1−μ) above. The right endpoint gives a lower bound e on E. Start bisection at min(h_upper,e). If this passes, credit only the cap loss. Otherwise retain a rejecting upper endpoint U and credit the interval width in T times e−U. The lower endpoint need never certify realizability. Retain zero further loss beyond u=2. The continuous integrals bound limiting normalized scores by the vanishing step size of finite insertions. For h≤.1945 a separate 500-interval static cap calculation suffices.

All scalar input units are 10⁻⁹ except the dual parameters specified in the source. Roots start with a floating estimate and are corrected to integer ceilings by exact comparisons. In A use the ceiling minus one for a lower bound. Widths use the lower left μ minus the upper right μ divided by two and rounded down. Loss totals are accumulated in units 10⁻¹⁸. All fourth-degree root radicands are below 10³⁷, well within signed 128-bit range. The largest tabulated K used in products is capped down at 10. The parameter grid and comparison products fit signed 64-bit or are widened before evaluation.

## Verification

Run `python3 -S replay_high.py --sanitize` with a C++17 compiler supporting 128-bit integers. The command also verifies a Machin upper bound for π, the small-h cap, and the final comparison with the [restricted lower endpoint](../../junqi/BIPARTITE_RESULTS.md). The five numerical quantities after the finite σ input in high.log are the density step, the number of time cells, the minimizing lower h endpoint, the uniform loss numerator, and the comparison loss numerator without the paired constraint. Only the paired run passes on this mesh.

For an additional check run `c++ -O3 -std=c++17 check_pairs.cpp -o /tmp/check_pairs && /tmp/check_pairs`. On each of 120,060,000 oriented intervals the checker shares the table generator, then verifies both endpoint lower bounds by minimizing the cleared quadratic over the permitted degree interval without using roots. It checks the residual table value after paying the first endpoint. This does not independently reproduce the static theorem or the entire integral.

The paired loss is at least 1649793714680991/10¹⁸, minimized at the cell starting at .197022. The small-h loss exceeds .0016541. Subtracting the lesser loss from 1/48+355/(113·128) gives the displayed upper bound. The corresponding loss without (3) is 1629282253322874/10¹⁸ on the same grid. No extrapolation below the certified cutoff is used.
