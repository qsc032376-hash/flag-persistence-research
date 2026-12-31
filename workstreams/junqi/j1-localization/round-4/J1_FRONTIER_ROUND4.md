# L40 · A remaining implication on one marked history

**Open lemma.** Take an atomless vertex probability space with a
symmetric binary triangle-free original relation $W$ and a complete
measurable chronological pair order. In uniform birth ranks $b\in[0,1]$,
originals occupy $[0,\int W]$. End credit at the first positive-measure
triangle witness, i.e. for an original $xy$ use
$D_{xy}=\operatorname{ess\,inf}_z\max(b_{xy},b_{xz},b_{yz})$.
If this history maximizes $\int W(D-b)/4$ over all such histories,
prove that almost every original pair $xy$ satisfies
$$
 \mu\{z: W(x,z)=W(y,z)=0\}=0 .
$$
The desired conclusion is a support property on triples. No numerical
score bound is in the conclusion. [The reduction audit](ZERO_DEFECT_THEOREM.md)
proves both its sufficiency for J1 and necessity, subject to the cited
marked representation. This is one remaining implication, not a claim
that a new proof of it has been found.

## A more restricted attack

Suppose the integral of the displayed uncovered mass on original
pairs is positive. It equals $2\sigma$. A maximizing counterexample
can be sought within the inherited localization of
[Round III](../round-3/FRONTIER.md), with each of the new necessary
conditions imposed simultaneously. In particular it must

* lie above $.2001$ in density, survive the [outer cover](GLOBAL_ROUND4.md)
  and the [additional global tests](GLOBAL_CANDIDATES.md),
* avoid every actual retained cut of the
  [global deletion theorem](GLOBAL_VARIATIONAL_RIGIDITY.md),
* have constant root credit and satisfy the joint conditional
  kernel and mixed-direction inequalities of
  [root stationarity](ROOT_STATIONARITY.md) on **the same order**.

A sufficient independent target is to show that, on these remaining
binary histories with positive uncovered mass and score at least
$B_*$, either the symmetrized root function is nonconstant or a bounded
nonnegative vertex weight of mean one increases the comparison
integral. That would contradict maximality by sampling. No implication
from positive uncovered mass to Hessian degeneracy is known here.
If this weight-only test fails, changing the order itself may be
necessary.

For a different all-order goal, [Focus 2](FOCUS2_COMPLETE.md) retains
even a proper bipartite example with a positive class of omission
above one half. Its size $.0127$ exceeds all current all-order
deletion allowances. One would need a bound coupling actual
survival of those low rows with the induced core chronology, or
another upper on the entire residual partition. The 95.3% extraction
alone cannot supply a profile theorem. Closing that partition would
still leave the other parts of J1.
