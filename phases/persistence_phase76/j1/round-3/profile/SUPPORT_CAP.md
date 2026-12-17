# J1 | Density-free strict exclusion by the prefix support

Use the designated triangle-free prefix score of Junqi PR 9 at revision
`7c808e7b14b8a871d38a402dc5da35abd0d16cc6`. Inputs in its
`workstreams/junqi/` are the support theorem in
`asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md` and the weighted chronological
grid in `e5-cap/CAP.md`. The two included C++ files are unchanged copies
from that revision. The extension here drops the original density window,
uses the cap on support, and treats both degree-collision examples.

## Statement

Let W be the prefix graphon, S its positive support, h and H their
respective unordered masses (half-integrals). Suppose S admits a cut
of smaller side a with almost every vertex missing at most a fraction k
of its opposite side in S. There is **no** lower or upper assumption on
h, H, the moments, or the positive values of W. For any order in the
prefix-limit model, each applicable row gives

    q ≤ U − (H−h)²/2.

| a at least | k at most | U rounded up |
|---:|---:|---:|
| .45 | .12 | .043721332590 |
| .4541 | .163 | .043721332590 |
| .46 | .177 | .043706184030 |
| .47 | .19 | .043687519949 |
| .48 | .20 | .043687519949 |

All are below B* > .0437272. For a ≥ .469, k ≤ .12 and H ≥ .24,
one can use U = .043486921761. These are sufficient tests, not a
characterization. In particular a binary kernel is tested on its own
actual holes, not a hypothetical larger support. For finite binary
prefixes with this cut add the standard h/(2n²) of the equal blow-up
comparison in PR 9 `e5-cap/ASPECT.md`. For arbitrary sequences converging
in cut distance to W, apply the limiting statement to the limsup; there
is no claim of a uniform convergence rate from a fractional limit.

## Proof

The support is triangle-free. Each internal pair on either side has
positive common opposite neighborhood since k < 1/2, so there are no
internal originals almost everywhere. By the support theorem the best
W score is at most the best S score minus (H−h)²/2, with the 1/2
coming from conversion of the ordered-pair penalty to unordered units.
It thus suffices to control S, retaining the chronology of every fill
*outside* S. Put z=a(1−a) and d=1−H/z. Automatically 0 ≤ d ≤ k.

Normalize each side separately to mass one. In the notation of CAP.md,
L_A and L_B are the integrals of normalized live mass over the two
internal clocks, and C the debit on the fill clock. All are nonnegative,
L_A,L_B ≤ 1/2. For the fixed order hold these numbers and d constant
in the following polynomial, writing z_s=s(1−s):

    G(s) = z_s² [(1−d²)/2 − C] + s³(1−s)L_A + s(1−s)³ L_B.

At s=a this is the full score through S, or an upper for a conservative
death decoration. On [.45,.5], G'' ≥ −.7: the first contribution is
≥ −.5 since −1 ≤ (z_s²)'' ≤ 0, the second is nonnegative, and the
third is ≥ (−6+18·.45−12·.45²)/2 = −.165.

At endpoint s the weighted grid upper w(s) for
s/(1−s)L_A+(1−s)/s L_B−C on mean range [D,M] gives

    G(s) ≤ z_s² [(1−D²)/2 + w(s)].

Each grid uses 1600,1600,100 blocks and upward-rounded weights. Entries
are ceilings in units of 10⁻⁸:

| s | cap | d: [0,.04] | [.04,.08] | [.08,.20] |
|---:|---:|---:|---:|---:|
| .45 | .12 | 21358590 | 21302299 | 20754901 |
| .4541 | .163 | 21148246 | 21157614 | 21009714 |
| .46 | .177 | 20833664 | 20871288 | 20835470 |
| .47 | .19 | 20345330 | 20404209 | 20488913 |
| .48 | .20 | 20110944 | 20204250 | 20376680 |
| .50 | .20 | 19272961 | 19371898 | 19574320 |

On each interval [l,r] both caps dominate its left cap. If u,v are the
endpoint score uppers in a fixed mean band, convexity of G(s)+.35s²
gives the upper (1−t)u+tv+c t(1−t), t=(a−l)/(r−l), c=.35(r−l)².
Maximize by clipping (v−u+c)/(2c) to [0,1]. This is done before any
optimization over orders. Taking the maximum over mean bands and
successive intervals gives the table. For the narrow case d ≤ .04,
repeat on nodes .469,.48,.50 at common cap .12 with grid values
20117099,19488907,18521201. All inputs satisfy the CAP.md verifier's
integer bounds: the reduced denominator of M/100 is at most 2500,
the weights are below 1.223, and cap ≤ .20.

## The exact Focus degree-law collision

For clarity, the two kernels of J1-midscale LINEAR_COLLISION §3 have a
complete x-by-y core, x=.42,y=.475; root masses ce and (1−c)e with
e=1−x−y=.105. Attach one group uniformly to x and the other to y with
edge mass t=(h−xy)/2 each and swap their assignments in the second
kernel. There are no other edges. Take h=.2401, σ=.007606368 and the
smaller root

    c(1−c)=t² / [e(h−σ−x(y+t/x)²−y(x+t/y)²)].

This fixes the same degree law in both. The exact bracket
.46999<c<.47001 gives a≥a0=x+.46999e>.469. Each root misses only
the other root group in support, of mass at most .53001e < .12a0.
The support density H=a(1−a)−c(1−c)e² exceeds h+.006. Thus both
kernels, despite original relative omissions above 22%, satisfy

    q ≤ .043467675320 < .04347.

This is an actual upper for all suffix orders, not an assertion that
the two optimal scores are identical. It does not close arbitrary
concentrated binary defects.

## Replay

`python3 -BS verify_support.py` checks the rational interpolation,
coefficient inputs and collision inequalities on the recorded ceilings.
`python3 -BS verify_support.py --full` also compiles the included unmodified
C++ driver and reproduces all 21 integer grid ceilings.
