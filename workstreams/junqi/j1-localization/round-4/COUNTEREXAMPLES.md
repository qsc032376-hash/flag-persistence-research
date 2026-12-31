# Counterexamples and negative controls

* **Two external claims do not imply two lost slots.** In
  [M13 example 3](SHARED_WITNESS_DUAL.md), the original $01$ is
  killed through both 3 and 4 when compared with core insertion
  $02$. There is just one loss at this slot. The [finite check](light_checks/pairs.py)
  explicitly finds both claims and the union.
* **Static four-set maxima need not be jointly attainable.**
  Each of the 41 patterns on four labels attains its marginal maximum
  in isolation. [The five-class strict discount](FOUR_LABEL.md)
  disproves simultaneous attainment of their average on the external
  comparison classes.
* **Failure of the new Focus tests to cover the row.** The exact
  [two-degree band with a full class](FOCUS2_COMPLETE.md) at
  $t=.0127,d=.225$ misses all thirteen tests. Its original density
  and defect lie strictly inside the prescribed ranges. No order
  above the benchmark is produced.
* **Equal edit does not force constant cross probability.** The
  [balanced example in M19](EDIT_EQUALITY_CLASSIFICATION.md) has
  constant degree but two different cross probabilities. At the
  critical density there is also an unbalanced equality case.
* **Projected chronology is insufficient for feasibility.** The
  [negative controls](light_checks/clocks.py) replay the decreasing
  and idle-clock switches from [the labelled audit](../../e6-final/labelled/README.md).
  Even falling degree moments can coexist numerically with the
  appearance of a new missing pair. All these switches are prohibited
  on an actual path.

The earlier [mixed test-cut warning](../round-3/GENERAL_HOLE_RIGIDITY.md)
still applies. The new caps below one half force a proper coloring on
the retained set. Isolates or internal originals outside the retained
set require the explicit attachment cost. The prior balanced,
unbalanced, isolated, concentrated-rectangle and pentagon regressions
are in [the parent replay](../round-3/light_replay.log). None of the
above examples disproves J1.
