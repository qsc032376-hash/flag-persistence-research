# A3.4 · Actual two-exception coefficient on the partial-root face

Baseline 5e82b225bbc6d915d0e19c39d1e8a96b448fbe73.
This audit proves the direct quadratic upper needed in the
fixed-gap competition regime. It does not infer a second-order
rate of convergence of the one-root coefficient or absorb its
mixed signed term; those are separate estimates.

## 1. Typed reference order and why the coefficient is continuous

Use ordinary core mass one, conditional probability measures on
the three vertex types A,B,E, ordinary masses a,b=1-a and
exceptional weight t. Here E has conditional probability one
before multiplication by t; it is not assigned its vanishing
whole-graph mass when taking a typed limit. Disjoint oriented
pair-of-pair samples are divided by four for unordered pairs.
This is the convention of FIRST_VARIATION and A2.7.

Rank births in the fixed reference mixture with probabilities
1/3 each for A,B,E. At each positive t all type pair laws of
birth are atomless: they are absolutely continuous with respect
to the global birth law because their mixture weights are
positive. A continuous reference CDF re-ranks their mixture to
uniform [0,1]. A common monotone transformation of birth and
death marks preserves the triangle constraints. Flattening
gaps of the birth distribution changes a strict comparison
with an independently sampled event birth only on a null
set: for each fixed comparison boundary its equal-CDF level
set has zero birth mass. Thus it preserves the disjoint
comparison objective a.e. No separate rank clock for each
type is imposed.

Now take convergent typed finite-pattern laws on this
reference rank, with the prefix threshold included. The
compactness and dissociation argument of A2.7 A2.1–A2.4
holds after assigning the finitely many fixed type labels:
conditional law of the pair marks, given independent vertex
types, uses independent pair variables; the reference mixture
law is dissociated. Marginal event birth is uniform, hence
each of the nine ordered conditional birth laws is dominated
by nine times Lebesgue measure, also in the limit. Prefix
membership conditions and closed triangle constraints pass.
In particular, for disjoint pairs and any fixed assignment
of the four type labels, the event birth is independent of
the entire first pair's marks. Both equality boundaries
b_e=b_f and d_e=b_f are therefore null. Portmanteau gives
continuity of each of the 3^4 typed probabilities of

    p_e=1, b_e<b_f<d_e.

Write the actual disjoint score in core units by giving the
three types masses a,b,t:

    P(t)=P0+t J+t^2 P2+t^3 P3+t^4 P4.

Exactly two E labels give P2, not a two-root marginal averaged
over the original small exceptional probability. In particular
0<=P2<=6/4. Continuity of its six terms (and the varying
a,b) is now justified on one common reference clock.
Reference time may contain positive type-specific bursts when
projected to the core clock; there is no claim that the
projected clock is atomless on every type. All strict tested
inequalities keep the reference births and death marks.

## 2. Which face is reached

Assume a->alpha_*, D->0 ordinary omissions, t->0, and a fixed
positive gap rho in both d_A(z)<=a-rho and d_B(z)<=b-rho on
typical exceptional roots. Suppose D/t is bounded and the actual
orders compete with the completed split to within O((D+t)^2).
Use the intrinsic ordinary bound P0<=F(a) (or the stronger
capped-core estimate in UNIFORM_TRIMMED_CLOCK); this is a
separate input, not a consequence of the double-root count.

Bounded higher coefficients first give P0->B_*. Dividing
the lower comparison minus F(a) by t and using
(1+t)^4 F(a/(1+t))=F(a)+t J_f(Y_*)+O(t^2),
where J_f(Y_*)->4B_*, gives liminf J>=4B_*.
Every typed subsequential limit has complete ordinary core.
The conditional root degrees converge jointly in distribution:
their powers and mixed powers are incidence star integrals
on extra independent sampled ordinary labels. Compact moment
determination and the fixed gap imply both gaps pass to the
limit. Since the complete A-B core is original, the triangle
constraint gives d_A(z)d_B(z)=0 a.e. in the limit (conditional
two independent original incidences would otherwise form an
original triangle). Apply the one-root theorem of
EXCEPTIONAL_PROFILE_OPTIMIZATION and MINIMUM_TOTAL_DEGREE:
each root contributes at most 4B_*; a root with 0<d_B<b_*
has strictly smaller upper, with the explicit minimum gap
given there. Hence J=4B_* on the limit and the root upper is
saturated almost everywhere. The positive fixed B gap rules
out a full B-neighbor root; therefore d_B=0 a.e. The fixed A
gap rules out a full A clone. Every typical root is an empty
or genuinely partial A-neighbor root, not one of the
delayed-full-clone types of CLONE_STOP_CLOCKS.

The equality chronology (§5 of EXCEPTIONAL_PROFILE_OPTIMIZATION)
then gives, in the same limiting law, all A contacts by core
internal coordinate zero; B contacts at their activation
coordinates; and first positive B contact infimum at core
internal coordinate zero. The core internal coordinate here is
s=(x^2+y^2)/2, not the smaller-side radius x. In particular the
positive initial B-only block with x=0 is not a zero-time burst.
Its nonzero B activation ranks have strictly positive s. The
B activation rank has atomless vertex-mass distribution, so
there is zero E-B contact mass at s=0. All these facts are
conditional on the actual limiting typed root, not on
independently optimized one-root clocks.

If D/t tends to infinity, the crude bounded coefficient
already makes t^2 P2=o((D+t)^2), so there is no need to prove
first-order face membership there. At t=0 there is no such
coefficient in the objective. These alternatives do not claim
a sharp P2 bound without the stated competition and face
hypotheses.

## 3. Two-root count without any loss from exceptional originals

Work on the limiting joint face just obtained, let a mean
alpha_* here, h=ab, and set d=E[d_A(z)], m=a-d.
There are exactly two placements of E endpoints in the two
unordered comparison pairs:
both in one pair, or one in each. The following bounds
cover every original-edge/event type; no independence of
two incident edges is invoked.

### Both E endpoints in one tested pair

One pair is E-E, the other is ordinary-ordinary. Their
unordered population masses are 1/2 and 1/2 respectively,
and the ordinary ORIGINAL mass is h.

* If the ordinary pair is original and E-E is nonoriginal,
  at most the ordinary original can be credited against that
  event.
* If both are original, the sum of the two possible directed
  credits is at most one on the same disjoint four-label draw:
  the two tested strict birth inequalities are mutually
  exclusive. In a sorted original prefix with inflated tags
  this sum is exactly one; the upper needs no such convention.
  Thus arbitrary interleaving of exceptional and core
  originals cannot increase this combined contribution.
* If E-E is original and the ordinary event is a suffix
  event, that contribution is zero a.e. Proof: ordinary
  nonoriginal events in a complete core are internal.
  Their core internal clock has a continuous cumulative
  birth law and no mass at coordinate zero. For a typical
  E-E draw both roots have every A contact present by
  coordinate zero. Given an internal event at s>0 choose a
  rational reference time r below its birth with positive
  core internal cumulative coordinate (continuity).
  At that r both roots have almost all A contacts; by Fubini
  and the triple constraint the E-E original's credited death
  is no later than r. This argument also applies when its
  originality is conditional on the actual pair mark:
  the zero failure incidence for almost every root pair
  stays null on restriction to an original pair. Such
  credits are impossible. If the E-E pair is not original,
  neither comparison in this ordinary-suffix case is credited.

Integrating the first two cases with unordered pair factors
therefore gives at most h/2 **in total**. This includes
E-E originals of arbitrary triangle-free pattern, and does
not discard their own prefix reward; it is exchanged against
the reverse comparison on exactly the same two pairs.
This argument avoids the potentially misleading claim that
an E-E original necessarily has zero credit against an
ordinary original inserted later in an unsorted prefix.

### One E endpoint in each tested pair

There are four placements with one E in each ordered pair;
the unordered factor 1/4 cancels them. Thus use two
independent conditional E-root/ordinary-label draws, with
ordinary mass on A or B as appropriate.

There is no E-B original of positive mass. If the
first pair is E-A original and the second event is E-B,
the credit is zero: the event's activation coordinate is
positive a.e. By the same rational-reference-time argument,
the first root has a positive mass of B contacts before that
event (first B contact coordinate zero). The complete core
cross originals supply the other triangle legs. Almost
every original of the first root has credited death no
later than that rational cut. Consequently not even an
E-A original on a different root can be credited on that
E-B event. This uses the partial-root chronology and actual
witnesses, not a declaration of deaths from the marginal
degree. The B population has atomless activation rank,
including in the initial B-only block, so no omitted burst
at x=0 invalidates this conclusion.

It remains E-A original against E-A event. The E-A pair
measure is a and its original submass is d. Two original
pairs have total product mass d^2. Swapping the disjoint
pairs preserves their joint law and their two strict birth
comparisons cannot both hold; hence directed success mass
at most d^2/2. One original and one nonoriginal event have
mass d(a-d) in the required directed ordering, with at
most that amount of success. Independence here is between
disjoint draws in the *same* typed marked law, not between
the two neighbors of one root. Dependence of the root
neighborhood on its hidden type, and arbitrary admissible
E-E original correlations, do not change the product
calculation.

Adding the two placement categories proves

    P2 <= h/2 + d^2/2 + d(a-d)
       = a/2 - (a-d)^2/2.                            (A3.4-J)

This is an actual upper on the coefficient of the joint
law, not an upper on a sum of separately optimized
conditional profiles. The argument permits conditional
pair randomness and arbitrary exceptional originals.

By typed continuity and convergence of mean d_A on any
convergent subsequence, (A3.4-J) yields

    P2_i <= a_i/2 - (a_i-E_i[d_A])^2/2 + o(1)

along the stated competitive fixed-gap sequences. A
contradicting positive limsup would have a typed limiting
face violating the proved inequality. The little-oh is on
the absolute coefficient scale; by itself it does not
control a vanishing deficit relative to an arbitrarily
small moving degree gap. This is why the fixed-gap
absorption and the signed ordinary/exception mixed
estimate are separate steps.

## 4. Genuine control with mutual exceptional originals

Take a complete ordinary A|B core, split A into equal
A1,A2, and take exceptional types E1,E2 with equal
conditional masses. The original root neighborhoods
are E1-A1 and E2-A2; make every E1-E2 pair original.
This prefix is triangle-free (the two original A
neighborhoods are disjoint). All other E-E and E-B pairs
are nonoriginal. On a common reference order put the
E-E originals first, then ordinary originals, then all
E-A originals, then the E1-A2 fill and the E2-A1 fill
in that order. All remaining E-E pairs are inserted
before the core internal clock starts. Finally use the
optimal core path and post B contacts at activation,
without advance. Each A contact earns h on the ordinary
core, and the subsequent B rewards are those of the
maximizing fast root; all E-A original suffix rewards
at positive core times vanish. At a=alpha_* this lies
on the joint face for the one-root comparison; the
internal exceptional originals affect the quadratic term.

There is a genuine ordinary-original credit on E-E
nonoriginal events (mass h/4), and E-E originals
credit later ordinary originals (mass h/4), since they
are all in the triangle-free prefix. Their combined
contribution is h/2 even though the second direction
is nonzero. For E-A comparisons the original-original
term is d^2/2 with d=a/2. With uniform private births
inside each fill rectangle, the first fill kills
almost every E2-A2 original at its starting time by
a positive root witness fiber, while E1-A1 survives
that fill. The second fill kills almost every remaining
E1-A1 original at its starting time. Thus the additional
original-fill comparison is a^2/16, not the maximal
d(a-d)=a^2/4. The actual P2 is

    h/2 + d^2/2 + a^2/16,

strictly below (A3.4-J) by 3a^2/16. One may instead put
ordinary originals first; the first two mixed prefix
directions exchange but their sum is unchanged.
The construction uses actual common reference order
and witnesses and illustrates why simply treating
exceptional originals as postponed events is unnecessary.
The exact rational control evaluates this algebra at
rational mass splits; the analytic construction works
also at alpha_*.

## 5. Dependencies and remaining scope

Read against A2.7 compact marked law and finite recovery,
FIRST_VARIATION reference measure, EXCEPTIONAL_PROFILE_
OPTIMIZATION §5–6, CORE_CHRONOLOGY_STABILITY, CLONE_STOP_
CLOCKS, PARTIAL_ROOT_AUDIT, UNIFORM_TRIMMED_CLOCK and
INTERNAL_EXCEPTIONAL_ORIGINALS. The relevant partial-root
chronology is an equality-face theorem, not a generally
valid finite-order claim. Complete core and rootwise
equality are forced only after the competition limit in §2.
In particular delayed perfect A clones require the separate
stop-clock correction when the fixed A gap is absent.

The accompanying exact controls test every placement
coefficient, strict two-pair exchange, arbitrary interleaved
original prefix, and rational marked mass calculations for
the mutual-original control. They supplement the continuum
Fubini and compactness proof; no finite numerics are
interpreted as a rate of convergence or proof of the
signed mixed term.
