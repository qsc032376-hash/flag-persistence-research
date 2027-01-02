# A3.7 adversarial audit · geometric decomposition and local ratio

**Source baseline:** commit `4137a1fc5486cf01bda590045f4d826b36c94152`
(PR #40), specifically [A3.2](../A3_2.md),
[A3.4](../A3_4.md), [A3_SYNTHESIS](../A3_SYNTHESIS.md),
[A1.6](../../../../sicheng/paper-a/a1/A1_6.md) and
[A2.7](../../../../sicheng/paper-a/a2/A2_7.md). At this
baseline the actual peer file A3.6 is not present; the ratio
audit concerns the available same mathematical implication
in A3_SYNTHESIS, not a claimed review of an unseen peer draft.

**Verdict:** no mathematical defect found in this geometry,
normalization or conditional ratio implication. The
chronological signed bound and competing-root limit remain
separate analytic dependencies, not consequences of this audit.

## 1. Target-size edit infimum and pullbacks

Let e0 be the actual prescribed-size edit D_*(W)>0 and let
e be the measured error of the chosen target cut. The allowed
common atomless extension supplies measurable divisibility;
take e0<=e<=e0+e0^3 by the definition of infimum. There is
no assertion that a minimum exists in a fixed representation,
nor that e is the final denominator. If the marked kernel
is represented on a different equivalent prefix, the common
coupling in A2.7 carries the kernel and prefix together.
Integrating the pullback over independent types preserves the
finite joint marked laws by the pushforward property of
the type projection. Atomless extra coordinates do not
change the pair law. Thus the choice of target cut does not
silently replace the actual order by some different optimal
order on the same support.

At cut A|B of masses k,1-k, the unordered discrepancy is
crossed missing mass M plus internal original mass I, where

    M = integral over A×B of (1-W),
    I = half integral over A² union B² of W.

There is no factor of two on M. The two side-integrals of
missing degree total 2M; only **this** expression uses both
orientations. The initial bad set of labels missing more
than the fixed cutoff tau=10^-54 has mass r0<=2e/tau
by Markov. Choosing e<=tau²/16 implies r0<=tau/8.

The proof does not require equality in a bad-set threshold.
Labels whose missing degree equals tau stay in the old good
parts. Absorption uses <=tau; residual labels fail both
tests, so have strict missing degree >tau on each old part.
An exact threshold-equality example below confirms that
these choices do not cause any gap.

For D_*=0 a sequence of target cuts with edit tending to
zero directly gives cut distance zero to the target biclique
(L1 mismatch is twice unordered edit). That is compatible
with the complete-biclique envelope but not in a positive
edit quotient. No assertion of a division by e0=0 occurs.

## 2. Weighted common neighbors and simultaneous absorption

For any two good labels on the same enlarged side, each
misses at most tau of the **fixed old** opposite part J.
From 0<=W<=1,

    integral_J W(u,z)W(v,z) >= |J|-2tau >0.

Nonnegative weighted triangle density is zero. Fubini
therefore forces W(u,v)=0 almost everywhere for these
pairs. This proves absence of same-side originals, not
merely absence of common full-weight neighbors. It is
valid for fractional entries of any arbitrarily small
positive weight. The argument does not incorrectly infer
a common neighbor from a lower bound on expected support
probabilities without accounting for the same labels.

A typical initially bad label cannot pass both fixed old
part tests. Its triangle integral over A0×B0 would be at
least |A0||B0|-M-tau(|A0|+|B0|)>.39²-e-tau>0,
using inclusion-exclusion for three factors in [0,1].
Both old parts have mass>.39 because the target masses
exceed .4 and r0<=tau/8. This contradiction proves
absorption is single-valued almost everywhere. The
simultaneous step uses the same old parts for every label;
there is no iteration or implicit repartition of previously
absorbed vertices. The common-neighbor argument applies
to old/new and new/new pairs alike.

This also resolves potential pathological null exceptional
fibers: all conclusions are a.e. by the weighted Fubini
identity, and changing null sets does not alter any edit,
mass, degree mean or sampled history law.

Let gamma be enlarged-core mass, t=(1-gamma)/gamma and
the core normalized measure be 1/gamma times the original.
The maximum missing degree in either normalized core side
is <=(tau+r0)/gamma<2tau<10^-52. The residual root bounds
d_A<=a-tau/gamma<=a-tau and d_B<=b-tau/gamma<=b-tau use
only the missing degrees of the original old opposite
parts; each old part is a subset of its corresponding
enlarged part. No normalization can reverse the inequality
because gamma<=1.

For a fixed typical remaining root, the normalized product
d_A*d_B equals the integral of its two edge weights in the
core rectangle. The integrand vanishes wherever the core
cross entry W(u,v)>0 by weighted triangle-freeness. On the
rest it is <=1-W(u,v). Thus d_A*d_B<=D in core units.
This estimate allows a genuinely two-sided root, and
does not force either specified degree individually to
vanish. It allows edges inside E without hypothesis on
their geometry except triangle-freeness.

## 3. Exact cross and internal exceptional accounting

Assign all E to the larger side. With p=gamma*a and
m=a-E[d_A] (for t>0), the discrepancy is exactly

    Delta_aug = gamma²(D+t*m+t*E[d_B]) + I_E,
    I_E = half integral over E² of W <= gamma²*t²/2.

The factor gamma² is correct for all unordered two-label
areas. The means over E use its probability law; t is its
mass relative to the normalized core, not its whole mass.
Missing E-to-A pairs, present E-to-B pairs, and present
E-internal pairs have disjoint supports. No exceptional
vertex or edge is deleted from the actual chronology.

For h=|p-k|, move precisely h mass to the indicated side
of the comparison cut. Exactly pairs with one moved
endpoint change their target indicator, of unordered area
h(1-h). Their weighted absolute edit changes by magnitude
at most one each. This proves the inequality for e0, even
if the chosen corrected cut is far from optimal:

    e0 <= h(1-h)+N' + gamma²*t*E[d_B]+I_E,
    N' = gamma²(D+t*m).

Here m+E[d_B]<=a+b=1, even for a fully heterogeneous root
population. In particular for t<=1 we get the slightly
more explicit crude comparison

    e0 <= h+D+t+t²/2 <= h+1.5(D+t).

On the other hand gamma>=1/2, D<=4(e+r0), t<=2r0,
h<=r0, and r0<=2e/tau give

    h+T <= (4+14/tau)e,   T=D+t.

Hence h+T=Theta(e0) on the positive near-infimum domain.
This does NOT imply a small numerical constant or an
equality between the actual edit and the comparison cut.
The constant can be enormous because the absorption
cutoff is fixed and tiny. Moreover

    (tau/4)T <= N' <= T.

This is sufficient to move the signed o(T²) remainder
to o((h+N')²), not an assumption that T/h is bounded
above or below. If t=0 use tm=0; no exceptional means
need exist. If T=0 the graph is a complete bipartite core
with p=a; if also h=0 then e0=0, outside the positive
edit domain. Thus h+N'>0 whenever e0>0, even on the
degenerate zero-core-defect branch.

## 4. Boundary counterexample to any stronger geometry-only assertion

This is a stress case for the proof's scope, NOT a
counterexample to A3.2 or the sharp signed result.

Fix target k near .432584, b=1-k, tau=10^-54, and
0<r<=tau/64. Let A0 have mass k-r, B1 mass b-2tau,
B2 mass 2tau, and Z mass r. Original binary edges join
A0 to all B=B1 union B2 and Z to B1 only. The cut
A0 union Z | B has exactly target width k and all
original edges crossed. Its only missing mass is 2tau*r.
For *every* target cut, original edge density is fixed
at k*b-2tau*r and target density k*b, so symmetric-
difference mass is at least 2tau*r. The displayed cut
attains this bound: e=e0=2tau*r. For r tending to zero
with r<=tau/64 this is within the tiny-cut regime.

The initial bad set is exactly Z: its missing crossing
degree 2tau is strictly greater than tau, whereas B2
misses only r<=tau in the opposite part. Z fails both
absorption tests. The retained core is complete bipartite;
D=0, gamma=1-r, t=r/(1-r), p=k-r and h=r. Its original
exceptional root satisfies d_A=0 and

    d_B=(b-2tau)/(1-r) -> b-2tau >0.

Thus t*E[d_B]/T approaches a positive constant, not zero,
while D/t=0. Moreover the all-roots-to-larger comparison
h+N' is about (1+k)r, much larger than the true 2tau*r.
This directly makes the following two tempting deductions
invalid: (i) product bound d_A*d_B<=D implies d_B->0;
(ii) augmented-cut edit may be used as the actual edit.
The baseline proof makes neither deduction: it invokes
the additional competing-history one-root classification
on this scale before using the sharper comparison.
No claim of near-optimal score is made for this stress
family, nor is any chronology supplied.

The same stress case can be made fractional by connecting
Z to all B with weight 1-2tau/b; it retains the same
density defect, exact edit and rooted degrees. Its support
is exactly the target biclique, so using support edit
alone would erase the positive weighted denominator.
This illustrates why the fractional score transfer must
use the fixed-W recovery and cut continuity, rather
than merely a support replacement.

## 5. Conditional ratio proof, all sign and zero cases

Assume the actual chronology satisfies the uniform signed
comparison in A3.4 supplying

    B_*-q >= (K/2)h² + (1/2)(N')² + o(h²)+o(T²),

and the joint maximizing-root face where D/t is bounded
and a competing history is required. This audit neither
proves nor silently strengthens these analytic assumptions.

* If T=0<h, use the exact complete-biclique value and
  its Taylor expansion. If T=o(h), the crude upper
  e0<=h+O(T) implies lower quotient at least K/2
  (positive), so no division by T is used.
* Otherwise any potentially violating subsequence has
  a further subsequence with T>0, h=O(T). Choose a
  finite **nonnegative** upper bound M on its actual
  quotient. Then q>=B_*-M e0²>=F(p)-O(T²),
  using e0<=h+1.5T, not a lower estimate of e0.
  The same-history competition assumption is legitimate.
* For t=0 the extra root term is zero. For t>0, take
  further subsequences according to D/t in the compact
  extended nonnegative range. Bounded ratio invokes the
  actual competing-root conclusion E[d_B]->0; diverging
  ratio gives t*E[d_B]=o(T) directly from boundedness.
  This covers D=0,t>0 and t=o(D) separately, without
  imposing a nonexistent root probability law at t=0.

Consequently e0<=h+N'+o(T)=(h+N')(1+o(1)), as
N'>=(tau/4)T. For h=0 and T>0 the same is valid since
N'>0. For h=T=0 the actual edit is zero, excluded.
With K>0,

    Kh²+(N')² - K*(h+N')²/(1+K)
      = (Kh-N')²/(1+K) >=0.

After dividing by the strictly positive comparison
denominator (h+N')², the lower limiting ratio is
c_*=K/[2(1+K)]>0. **Only then** use the actual upper
e0<=(1+o(1))(h+N') to get the same lower bound
with e0². For sufficiently late indices the numerator
is positive, so the direction of division is valid.
A comparison-cut estimate in the wrong direction, or
directly dividing a negative error by e0², would not
justify this step. Here the preliminary positive ratio
does. Since h+T=Theta(e0), the scales also admit a
bounded relative comparison constant; neither proof
requires that constant approach one.

This covers all subsequences: if h/T has no bounded
subsequence then T=o(h), otherwise take a bounded one;
the degenerate T=0 branch is separate. There is no
assertion of a fixed-radius exact c_* coefficient.

For the all-graphon lower bound, apply the binary
uniform inequality c<c_* in a neighborhood using the
A2.7 recovering finite prefixes of each **fixed** W,
the binary finite lift and A1.6 edit continuity. Taking
the finite limit first avoids a denominator tending to
zero with an uncontrolled finite error. The weighted
geometry above is directly valid; it does not itself
supply a weighted chronology theorem. The support
penalty alone is not used as a replacement for this
envelope argument.

## 6. Exact adversarial controls and limits

Run the independent supplement checker
`python3 -BS workstreams/junqi/paper-a/a3/supplement/verify_a3_7_geometry.py`.
It recomputes full weighted edit directly from a finite
block matrix, uses exact threshold equality for both
initial retention and absorption, reconstructs normalized
core deficits and the raw augmented cut error, and tests
the binary and fractional stress family in section 4
at multiple decreasing positive masses. Separate
complete-biclique cases on both sides of the target
check T=0<h, and a weighted target split with positive
cross holes checks h=0,T>0. The complete-biclique
exact minimizing-cut expression is verified by the
convex cross-overlap argument, not assumed from the
cut chosen by the checker. Rational controls also
check the square in section 5 including zero arguments.

The controls are arithmetic and actual prefix constructions,
not an optimization over all possible marked histories.
No local chronology, peer manuscript or global J1
claim is certified here.
