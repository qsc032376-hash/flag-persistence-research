# LXXIII-D: uniform local estimate as exceptional mass vanishes

This is an extension of Junqi's [PR #9](https://github.com/qsc032376-hash/flag-persistence-research/pull/9) at [a8a9e86](https://github.com/qsc032376-hash/flag-persistence-research/tree/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/effective-local-radius). The comparison is with that revision's sufficient radius of 10^(-1000000); the new sufficient radius is **10^(-4039)**, not a best possible radius.

For a triangle-free designated prefix and **any admissible suffix** in the same marked limit model, if the prescribed-size unordered edit distance s = D_* is at most 10^(-4039), its score satisfies

    q <= B_* - 0.1598167563 s^2.

The stronger coefficient approaches K/[2(1+K)] with one-sided error O(s^(1/24)), where K = -F''(alpha_*). The argument keeps the mixed loss -tmD and pays for exceptional reoptimization from one shared ordinary deficit. It does not divide into D/t regimes. See [local proof](local-proof.md).

The [finite transfer](finite-transfer.md) gives an exact fractional cut formula and the post-insertion score bound Q/n^4 <= q_lift + h/(6n^4) for n >= 3. This uses h for the number of original edges, not the split displacement of the limit proof.

Run from this directory:

    python3 -B verify.py

The replay uses exact rational arithmetic for the endpoint comparisons and brute-force comparisons for the finite cut and chronology identities on small graphs. These checks do not machine-formalize the analytic lemmas in PR #9. This PR is local in edit distance, concerns the designated-prefix score, and makes no claim of macroscopic exclusion or of proving C_* = B_*.
