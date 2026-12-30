# L09 · Closed faces and limiting statements

Take unordered masses, $s=D_*$ at fractional prescribed size and
$B_-=.04372729422144104836$. The following are designated-prefix
uppers for every history. Except for the optimal zero-edit face,
all requested equalities have strict separation. The quoted
decimals are rational endpoints.

| Face | Limiting upper or restriction | Reason |
|---|---|---|
| $s=.152176$ | $.043725083654649687$ | At $h\ge.1997$, [pivot (1)](PIVOT.md) already forces $s<.147588$. At smaller $h$ use the next row. |
| $h=.1997$ | $.043725083654649687$ | The last low-density slab ends at 199700 millionths inclusive in the [degree history check](../../e6-chain/levels/verify.py). |
| $h=.24925$ | $B_*-.000012$ | [DENSE](../continuation/DENSE.md) takes the closed upper deficit $.00075$. Its first-crossing and contact inequalities have strict slack. |
| $\sigma=.22s^2$ | $B_*-.003s^2$ if $h\ge.1997$, otherwise the low-density upper | [STRATA](../continuation/STRATA.md) already includes equality with $.0027$. The [quarter criterion](STRATA25.md) strengthens it and includes its own outside face. |
| $\sigma=.040900$ | $.043725083654649687$ | This exceeds $31/800$ in defect. Use the closed low-density and BAND intervals below. |

The last face was also covered in [Sicheng's high-tail proof](https://github.com/qsc032376-hash/flag-persistence-research/blob/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1/HIGH.md).
The stronger Junqi bound uses [these level ceilings](../../e6-chain/levels/replay.log).
For $\sigma\ge31/800$ and $.1997\le h\le.2021$ the BAND maximum
is $.043721919268141324$. Above $.2021$ use
$h-4h^2<31/800$ by monotonicity. Below $.1997$ the GLOBAL
low-density maximum dominates the BAND upper. The [joint check](joint_moment_edit.py)
tests the exact fractions and monotonic endpoint. In particular
there is no need to extrapolate a numerical fit to equality.

At $s=0$ and $\sigma=0$, the optimal complete bipartite construction
attains $B_*$ in the limit. Any assertion of strict separation on
the entire parabola without positive edit would be false. For
uniformity fix $s\ge\rho>0$ and substitute $\rho$ only in the
conclusion of the loss bound. A positive pointwise gap on a
nonclosed test domain need not have a positive infimum there.

## Finite interpretation and rounding

* In the low-density and BAND tests add $h/(2n^2)$ to the finite
  upper. For DENSE use $n\ge1000$ and $1/(8n^2)$. In the quarter
  test use $1/(8n^2)$. These corrections may exceed a limiting
  margin at small $n$. The pivot is a fractional-cut inequality
  on the equal-block blow-up and uses no score correction.
* At nearest integer target, edit differs by at most $1/(2n)$.
  Splitting labels allows nesting with that cost, and for an
  integer target move two partial memberships in opposite
  directions to a better endpoint by convexity of crossing along
  that segment. Thus lower tests on fractional edit can use the
  rounded value less this error, clipped at zero. An upper test
  needs the opposite direction. See [localization](../LOCALIZATION.md).
* Equality **in the limit** need not be eventual equality of
  empirical input inequalities. Use cut continuity of $s$, star
  convergence of $h,V$, and the closed limiting degree-history,
  DENSE and quarter arguments. In particular take limits in the
  peeling and root inequalities before applying their slab tests.
  The polynomial envelopes are continuous within each closed
  interval with shared endpoints. Every outward square root used
  in the new comparisons is bounded by integer squaring.
  Do not infer eventual exclusion by applying a finite threshold
  to a sequence approaching it from the wrong side.
