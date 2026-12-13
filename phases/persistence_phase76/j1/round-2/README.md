# J1 — Near-extremal structure, second round

The first J1 checklist item remains open as an all-midscale classification. These results give a strict score separation for a previously surviving real prefix, quantitative inverse structure at two sharp structural faces, and a sharp local score cone. The packet contains J1 only.

## Strict score exclusions and scope

- WIDTH.md / TWO_PATCH_STRICT.md: the specific two-patch witness in Junqi's latest E6 residual is now excluded against \(B_*\), **for every suffix**, not just by a stationarity gap against \(C_*\). The balanced degree box \(h\in[.24007,.24013]\), \(\deg_{A\to B}\ge .25\), \(\deg_{B\to A}\ge.48\) has upper .04366876329709375 in the bipartite case, .04368065942334375 with internal originals. These are asymptotic bounds with inherited finite correction \(2/n\).
- STATIONARY_MOMENT_FACE.md: at \(h=h_*\), graphs nearly saturating the exact edit-moment upper face (relative slack ≤\(10^{-6}\)) are separated from \(C_*\) by \(10^{-5}D_*^2\). This result is not a claim of score below \(B_*\).

- ORIENTATION_FREE_STATIONARITY.md: explicit orientation-free exclusion zones relative to the unrestricted supremum, with a rational triangular Bernstein checker (SymPy). It is a separate variational test, not a bound below the biclique benchmark.

## New structure

- CHRONOLOGY_STABILITY.md: fixes a common nested rank system, with uniform radius mismatch \(O(R^{1/4})\) at a shared clock (the exponent is sharp). Gives the stronger all-order \(q\le B_*-.1D_*^2+270000\sigma^{4/3}\) gate; this is still only a necessary region.
- LINEAR_CORE.md: a near-\(C_*\) order requires a linear exceptional mass \({>}5D_*/8\) on each prescribed split to leave any two-sided 2%-capped core. Arbitrarily realigning the core still needs \(>.55D_*\) with its smaller side at least .42.
- CUBIC_PENTAGON.md: under the cited PR #9 core and star estimates, approaching \(B_*\) to \(o(\sigma^{3/2})\) forces the maximum cut to have \(I=o(\sigma^{3/2})\); the sharp structural edge-mass face has positive sharp lifetime loss at this higher scale.

- MOMENT_FACE_STABILITY.md: if \(\epsilon\) is slack in the exact edit-moment upper bound at a specified aspect, edit by at most \(34\epsilon\) to the explicit extremal biclique plus isolates. If the comparator's two nonisolated part masses can float, the constant is 10. Equality determines the entire support structure, not just the degree law.
- MAXCUT_FACE_STABILITY.md: at the sharp \(I\sim [2/(3\sqrt3 h_*)]\sigma^{3/2}\) boundary, one almost-square missing rectangle carries all but \(o(\sigma)\) of core holes, and nearly all effective exceptional roots share it. This is a structural saturation result, not yet a statement that competitive scores must saturate that boundary.
- QUADRATIC_CONE.md: sharp local \((h,\sigma,D_*,q)\) slopes and attainable one-sided omission geometry under the signed receipt in PR #14. When \(h=h_*\) the sharp local loss coefficient is .1894545962. This is a small-defect asymptotic result, not an effective global radius.

## Replay and sources

Run ./run_all.sh using Python 3 and C++17. Run verify_stationary_bernstein.py separately with SymPy installed. Compiles the same pinned verifier with new rectangle parameters and assertion/UBSan checks, replays exact weighted cuts and algebra, and prints checked bounds. The score objective is designated-original lifetime. The preceding E6 core-cap and J1 exact-moment notes are bundled as inputs. Repository source: Junqi PR #9 at 7c808e7b14b8a871d38a402dc5da35abd0d16cc6; PR #14 signed receipt at aec5e01bccff6ddbf3b1702692e983e3e957d0de.
