# J1: a global cubic lower-tail law for original degree at near-optimality

Let \(H\) be any triangle-free original prefix with limiting designated score \(q\), original mass \(h\), and unrestricted comparison supremum \(C_*\). Put \(\epsilon=C_*-q\). For any vertex set \(E\) of mass \(e\) let \(g\) be the mass of all originals touching \(E\), counted once. Then
\[
 \epsilon\ \ge\ C_*e^4 - (1/2-h)g-g^2/2.                 \tag{1}
\]
In particular a limiting optimizer has no positive mass of isolated vertices, and for any \(d\ge0\) with low-degree mass \(e_d=\Pr(f\le d)\),
\[
 (1/2-h/2)d\,e_d+\epsilon\ \ge B_* e_d^4.                \tag{2}
\]
At exact attainment this gives \(e_d\le[(1/2-h/2)d/B_*]^{1/3}\) for \(d>0\). This is a global incidence necessity, not a comparison of all scores against \(B_*\). It uses neither a good cut nor a small-defect assumption.

## Declaring fewer originals costs the stated quadratic

Forget all \(g\) originals touching \(E\), but keep their events. Put these forgotten events after the remaining prefix, before the old suffix, preserving the old suffix states. No triangle has yet formed because the full original prefix was triangle-free. The prefix plus these just-relabeled events now give kept originals \((h-g)^2/2+(h-g)g\) instead of \(h^2/2\), losing \(g^2/2\). Later the removed originals could have contributed at most \(g(1/2-h)\), while the same kept originals are credited. The modification is allowed in a marked-law limit by refactoring the triangle-free prefix and re-ranking conditional births, or by the finite identity with its diagonal corrections. The new designated prefix isolates \(E\).

## Isolates can host their own optimal instance, with no old credit loss

For an original prefix on \(C=V\setminus E\) with \(E\) isolated, the \(E\)-\(E\) events cannot witness any core original, whose two endpoints both lie in \(C\). Move all \(E\) internal events directly after the designated prefix. This does not change the law of any retained pair's survival at other events; on the moved events every core original now earns its maximal initial credit.

Replace the internal order on \(E\) with any order and its own triangle-free prefix, placing those new originals after the core originals within the merged prefix. The merged prefix is triangle-free (no cross originals). The moved events still give all former initial credit to core originals, and the new originals contribute their own independent within-\(E\) lifetime during that block. Any later new-original credit may be ignored. Taking \(E\)'s standalone order to approximate the unrestricted optimum gives a gain \(C_*e^4\) in the limit, with no assumption that an exact optimizer must exist in finite graphs. Combined with the preceding declaration loss this proves (1).

In a finite graph on \(n\) with \(m\) originals and \(g_{\rm ct}\) removed originals, the declaration loss is at most \(\binom{g_{\rm ct}+1}{2}+g_{\rm ct}[\binom n2-m]\). On a standalone block of \(k\) isolates the score increase is the exact finite designated optimum at \(k\). These two statements are finite, not a claim about fixed-prefix Betti sums.

Finally take \(E=\{f\le d\}\). Then \(g\le\int_E f\le d e\) and \(g\le h\), so \((1/2-h)g+g^2/2\le(1/2-h/2)d e\), proving (2). A related edge-mass conclusion is
\[
 g\ \ge\ \sqrt{(1/2-h)^2+2(B_* e^4-\epsilon)_+}-(1/2-h).
\]
In particular a positive-mass component cannot be almost entirely internally sparse at a near-optimum; no statement of connectedness is inferred.
