# A3.7 independent review · sharp-family exact edit

Reviewed the actual Sicheng branch commit
`751de6f487ed6ae3e5dcaed22aefc7ed63b24be6`, file
`workstreams/sicheng/paper-a/a3/A3_5_1_EXACT_EDIT.md` and
its associated exact checker `verify_a3_5_1.py`.
The commit was read by object ID, not by checking out or
editing the other workstream. This review concerns the geometric
denominator only. **No mathematical defect found in A3.5.1.**

## All measurable cuts, including split isolates

Let A,B,Z have whole-graph masses a,b,r with a+b+r=1 and
0<k<=a<=b. For any target side U of mass k, the three actual
intersection masses x,y,z satisfy x+y+z=k and are individually
bounded by a,b,r. This parametrization includes arbitrary
measurable splitting, not just cuts along the given classes.
It also applies to any common atomless extension: pull back
the three classes, and use the actual target side on that
extension. Conversely every feasible triple can be realized
by measurable divisibility of the classes. Thus there is no
additional admissible cut geometry outside the optimization.

The overlap of W=A×B and the target cut is
x(b-y)+y(a-x), in unordered edge units. The original and
target edge masses are ab and k(1-k) respectively, so
symmetric-difference mass is their sum minus twice this
overlap. Substitution of x=k-y-z gives exactly

    E(U)=ab+k(1-k)-2kb+2bz+2(b-a)y+4xy.

All residual terms are nonnegative without a further
assumption on how U splits the isolates. Since b>0 and a>=k,
one can choose a k-subset of A; it attains zero residual.
This proves the asserted infimum and its attainment.

## Equality, tied side sizes, distance

For a<b, the first two positive-coefficient terms force
z=y=0 at equality, hence U lies in A up to null sets.
For a=b, equality forces z=0 and xy=0; the only minimizing
target sides lie in A or B. If k=a=b, both entire classes
qualify (the unordered cuts are complementary when r=0);
the checker counts target **sides**, rather than collapsing
complementary labels. This is consistent with the lemma.

For a<b, every minimizing target side is a k-subset of A.
The mass outside A in U is y+z. Any such repair of equal
total mass removes at least y+z, and can achieve this by
retaining U∩A and choosing y+z more from A\U; its available
mass a-x is at least k-x=y+z. Hence the least symmetric-
difference measure is exactly 2(y+z). The excess is at
least 2(b-a)(y+z), with equality for a k-subset of B,
which exists because b>=a>=k. No strictness at a=b is
claimed for that distance estimate.

## Whole-mass specialization

For k=alpha_*, a=k+h, b=1-k-h-r, the hypothesis a<=b
is exactly 2h+r<=1-2k. On a minimizing U contained in A,
the actual removed edge area is h b and added area is
k(h+r). Their sum is

    D_*(W)=h+kr-h^2-hr.

This reproduces the established expression and is positive
for h>0 under the hypotheses (also for r>0,h=0).
Substituting r=Kh/k gives
(1+K)h-(1+K/k)h^2, and b>a holds for
0<h<(1-2k)/(2+K/k). The boundary is the tied-side case
already verified above. The limiting squared edit
denominator is (1+K)^2 h^2. Every displayed mass is in
whole-graph units; no (1-r)^2 factor is missing.

## Independent checker replay

Executed the source from the exact reviewed object directly
with Python assertions enabled (`git show SHA:path | python3 -BS -`).
It creates literal undirected bitmask edge sets and independently
enumerates every target subset for all integer splits through
n=12. It compares the minimum found by bit count, all equality
sides, actual symmetric-difference repairs, and rational
specializations rather than assuming the continuum formula.

Observed successful output:

    {'cuts': 26141, 'equal-side cuts': 9370,
     'partitions and targets': 336, 'positive sharp gaps': 2717,
     'split isolates': 6347, 'strictly mixed': 4247}
    Rational scale and boundary tests 112
    PASS

The finite controls check arithmetic and the full finite cut
enumeration; the measurable triple calculation is the
continuum proof.

## Remaining suffix proof

The actual remote branch `sicheng/paper-a-a3` was checked
by exact head lookup during this review and was still at
`751de6f487ed6ae3e5dcaed22aefc7ed63b24be6`. A3.5.2 was
not available for review. This note therefore does **not**
certify its forthcoming suffix construction, legal designation,
missing lifetime O(r^3), finite recovery, or sharp-score
numerator. The geometric lemma does not turn A×Z fills into
originals. The later suffix proof must keep them nonoriginal,
charge their unavailable designated lifetimes in whole-graph
units, and exhibit a compatible actual order; the previous
SHARP_LOCAL_MODULUS construction is a dependency to be
checked against that actual new commit, not a substitute for
reviewing it.
