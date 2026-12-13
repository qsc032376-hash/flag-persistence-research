# J1: direct score exclusion of the realized E6 two-patch prefix

**Theorem (integer-assisted, every completion).** Take a triangle-free prefix with a balanced cut \(|A|=|B|=1/2\), total original density \(.24007\le h\le.24013\), and the following original *cross* degree bounds:
\[
\deg_{A}(v)\ge .48\quad(v\in B),\qquad
\deg_B(u)\ge .25\quad(u\in A).
\]
If the original prefix is bipartite on this cut, its limiting designated-original score is at most \(1397400425507/32000000000000\). If not, the corresponding bound is \(1397781101547/32000000000000\). Both are strictly below \(B_*\). The mixed case has no internal originals on \(B\), by the common-neighbor rule, and maximum internal original degree on \(A\) at most .02: for an original \(A\)-\(B\) neighbor of any row, all original internal neighbors of that row must be missing from the column, and every row has such a neighbor. The normal finite error \(2/n\) in the earlier profile proof still applies; strict asymptotic comparisons do not automatically become strict finite comparisons.

## Why the same profile proof now applies

See Sections 1–5 of [the pinned profile comparison](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/e5-profile/README.md). This round changes the rectangle input, not the temporal accounting. In any original empty rectangle of positive area, the row mass is at most .02 (by the column degree), and column mass at most .25 (by the row degree). This is inherited by all current empty rectangles as pairs are added. In the pinned step bound one may take \(t_0=0,k_0=.25\) in whole units. For \(d>0\), the live-column rectangle requires \(l\le k_0\), and \(V-l\ge (V-k_0)_+d/.02\) since \(d\le.02\). For \(d=0\) the same linear hinge costs zero. Thus the step-bound maximum keeps exactly the three endpoint possibilities, now with \(\mathrm{least\_dead}(T,0)=\lfloor\sqrt T\rfloor\). The current maximum empty area is at most \(.02\cdot.25=.005\), so extend the last outward area endpoint from 17000 to 20000 on pair scale \(2000^2\); the same intermediate endpoints still cover. The mixed proof's \(\ell_{\rm int}\le .04M\) remains valid and is priced once.

This chain retains one monotone two-clock path, with any interleaving of the two internal event sets and cross fills. It is not a max over independently optimized scalar snapshots integrated along an unconstrained path. Slack from the largest-empty-rectangle terms is an upper envelope within the established temporal DP.

## The previous realized witness

The remaining [two-patch example in Section 6](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/e5-profile/README.md#6-a-remaining-example-at-the-same-moments) has \(h=.2401,\sigma=.007606368\). Its two column deficiencies are .02 and .0196, and its maximum row deficiency is .25. It therefore meets the inputs above, including the row bound that earlier rectangle options did not exploit on this example. This is a strict gap against \(B_*\) for **all** orders of this witness, not merely a tilt forcing a gap to \(C_*\). At least one explicit prefix formerly listed in both E6 ledgers is now eliminated by a temporal score certificate; unresolved parameter cells are not thereby all eliminated.

Compile verify_width.cpp with C++17. It adapts the pinned integer verifier and checks both exact numerators. The integer range checks with the new endpoint require only replacing the constant \(17000^2\) by \(20000^2\) in the cited bound; square roots are corrected and checked by integer products.
