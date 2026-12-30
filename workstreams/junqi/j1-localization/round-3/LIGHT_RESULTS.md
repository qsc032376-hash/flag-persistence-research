# L11–L20 · Regression register

Run **python3 -BS light_replay.py** and compare [the exact log](light_replay.log).
The script imports the check functions from this directory. It does
not run a numerical optimizer to infer a continuous upper.

| ID | Replayed check | Interpretation |
|---|---|---|
| L11 | In [attachment_verify](attachment_verify.py), count successful slots by direct installed triangles and independently by lifetime intervals. Check restriction, union and $n^4$ normalization on 8640 four-label cases. | Includes diagonal and shared-endpoint terms. [The identity](ATTACHMENT_DECOMPOSITION.md) is exact. |
| L12 | 2880 cases with no external labels give $J=L=0$. | In [the path bound](JOINT_ATTACHMENT.md) the sum, multiple-label and overlap terms all vanish. In [H18](TAIL_CONTACT.md) $D_C=D,c=1$ and the full retained estimate remains. |
| L13 | Compare the one-root recursion with maxima obtained by actual orders, grouped into 114 problems among 2880 cases. | The finite one-root equality uses the unit loss price. An isolated label can earn $J=2$ in count units with zero premature deaths. |
| L14 | 2880 four-label cases and 720 five-label two-root histories, with 48 strict overcharges in the latter. Also use a retained $K_{3,2}$ and two isolates. | The union can cost one slot when the witness sum costs two. [Fractional prices](FIRST_DEATH_CHARGING.md) prevent this. |
| L15 | Check balanced and unbalanced bicliques, isolates, a missing rectangle, equal and unequal five-cycle blow-ups under two labelled orders and three retained sizes. Compute the mixed half cut and the old $.06$ obstruction. | These are test cases. On the balanced biclique with mixed test cut, $E_2=0$ and $D=1/8$. The size restrictions in [H18](GENERAL_HOLE_RIGIDITY.md) matter. |
| L16 | Re-evaluate profile jets at both rational endpoints and at $1/2$ with the [512-term routines](../../effective-local-radius/verify_curvature.py). | Opposite derivative signs bracket the optimum using the inherited curvature theorem. At the true split $s=D=\sigma=0$ and $s_0\ge0$, with no removal or quadratic hole penalty. The balanced value is $1051/24576$. |
| L17 | Check row identity, neighbors on $x=15/32$ and $D=1/64$, and all aspect joins, degree cutoffs and witness moments in [focus2_certificate](focus2_certificate.py). | Both orientations are retained at $x=y=1/2$. Strict excess tests remove entire closed upper faces. A label exactly at a deletion threshold stays. The directional cap test at the $.476$ boundary rounds its upper mean **up**. |
| L18 | In [multi_projection](multi_projection.py) test exact repeats, complements, a zero column and two directions approaching dependence down to an atom of mass $10^{-30}$. | The dual inequality stays exact with no tolerance. Adding two full equal projections fails. |
| L19 | In [consistent_clocks](consistent_clocks.py) reject a backward clock, an idle-side endpoint change, new holes despite falling moments, and an idle degree-preserving swap. Test signed cell and rounding mutations. | Necessary transition tests only. These include the two [chronology controls](../../e6-chain/README.md). |
| L20 | Reconcile both 710-row tables, check the Focus 2 margins and a parabolic equality polynomial. | [Remaining proposition](FRONTIER.md) is open. The polynomial tests a normalization in (1)–(2), not the proof. |

The full clock grids and all scalar receipts have separate replays.
The sample controls do not certify graph realizability of arbitrary
box vectors, exact global optimality or a field-independent Betti
bound for a specified prefix.
