# Effective unrestricted local rigidity

**Proved analytically with rational numerical certificates.** For every asymptotic triangle-free designated prefix and every chronological completion, in unordered target-size edit distance,
$$
 0<D_*\le10^{-1000000}\quad\Longrightarrow\quad
 q(H)\le B_*-0.1598167563502947\,D_*^2.
$$
For a finite prefix at $D_n\le10^{-1000000}/2$ the same upper on $Q^*(H)/n^4$ holds with an additional $3/n$ whenever $n\ge2\cdot10^{1000000}$. The explicit lift in fact needs only $c/n+1/(4n^2)$ with the chosen coefficient $c$. The threshold is a sufficient one. The result covers arbitrary degrees, nonbipartite originals, internally adjacent residual roots and arbitrary suffixes. The exact optimized certificate gives $0.1598167563502947897905<c_1<0.1598167563502947897906$. [Main proof and actual-edit reduction](EFFECTIVE_LOCAL_RIGIDITY.md) · [Optimized transition](EFFECTIVE_SIGNED_SQUARE.md#joint-choice-of-transition-scale)

| Question | Result |
|---|---|
| Can each root demand the entire ordinary deficit? | The conditional root measure has mass one. At an ordinary pair the request is the mean witness indicator. Union-minus-mean bounds the reserve, including a half-symmetric-difference lower bound for incompatible profiles. Both endpoint roles at ordinary fills are tracked. [Shared-witness proof](SHARED_WITNESSES.md) |
| How does a nearly maximizing star approach the ideal face? | Every typical star can be projected to the optimal core at the same split and internal time, with reward loss at most $200H^{1/24}$ and both contact errors at most $20H^{1/24}$, $H\ge R+D$. The original-degree and radial moduli of the ideal star then apply at actual cuts. [Projection](EFFECTIVE_ROOT_CLOCK.md) · [Ideal star](IDEAL_ROOT_MODULUS.md) · [Independent projection proof](EFFECTIVE_BRIDGE.md) |
| Does the two-root estimate hold without a first-order score test? | An exact order through a complete optimal ordinary core with delayed root contacts has $D=R=0$ and $P_2-(a-m^2)/2\ge(a-b)^2/8>0$. For competing orders the common-cut integral bounds both exceptional-original survival and mixed contacts. [Construction and two-root estimate](EFFECTIVE_TWO_ROOT.md) |
| What pays for a change of the ordinary order? | The positive inversion rows bound its one-root benefit; one completion of the square pays for all such changes. The missing ordinary original on an early root contact retains the full signed $-tmD$ up to a relative mixed allowance. [Signed receipt](EFFECTIVE_ONE_ROOT_RECEIPT.md) · [Relative budgets and resulting square](EFFECTIVE_SIGNED_SQUARE.md) |
| How large are the cubic and quartic terms? | $P_3\le13/48$ and $P_4\le(17\sqrt{17}-25)/768$ by direct counting. Projection gives the stronger $P_4\le C_*<.045356$. The full normalization contributes a positive reference Taylor remainder between $at^3/48$ and $at^3/6$. [Endpoint counts](HIGHER_ORDER.md) · [Reference Taylor formula](SPLIT_CURVATURE.md) |
| Which split penalties and edits are certified? | $-F''\ge.469796085885$ on $\lvert\alpha-\alpha_*\rvert\le10^{-13}$ and $-F''\ge.4682744263499$ on the wider interval of radius $10^{-3}$. The edit in the theorem is minimized over all target-size bicliques, with explicit side-size adjustment and finite rounding. [Curvature](SPLIT_CURVATURE.md) · [Edit and exact finite clock lift](EFFECTIVE_EDIT.md) |

The complementary macroscopic edit regime and equality of the global unrestricted constant with $B_*$ remain open. Whether the *exact* limiting quadratic coefficient works on a neighborhood of positive radius also remains open. These results concern the designated-prefix lifetime objective. The proof is an ordinary mathematical proof with exact numerical replay.

The [independent audit](../PR9_AUDIT.md) gives the stepwise analytical checks and corrections, including the common trim for conditional kernels. The [author's review checklist](REVIEW.md) gives the dependencies of equations (2)–(10). The [Betti bridge](../BETTI_BRIDGE.md) explains the role of the free graph in a true filtration.

## Independent replay

Use Python 3.10 or later and its standard library. From this directory run

```sh
python3 -BS verify_curvature.py
python3 -BS verify_effective_radius.py
python3 -BS verify_shared.py
python3 -BS verify_root_projection.py
python3 -BS verify_bridge.py
python3 -BS verify_two_root.py
python3 -BS verify_higher_order.py
python3 -BS verify_effective_edit.py
```

The first two scripts regenerate the certificate values in memory and compare them with the archives. The scalar certificate records 119 exact comparisons, including the million-place exponents, the chronological receipts and both transition scales. The finite replays separately test 106,396 optimal-through-cut cases for the two-root bound, 2,880 four-label order/prefix choices for the higher terms and 2,880 for the finite lift. Finite checks validate conventions and constants; the continuum bounds follow from the inequalities in the linked proofs. [Curvature certificate](curvature_certificate.json) · [Final scalar ledger](effective_radius_certificate.json) · [Shared-witness replay](shared_witness_checks.json)
