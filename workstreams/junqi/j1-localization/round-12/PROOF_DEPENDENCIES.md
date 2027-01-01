# Review register

All proofs here concern the marked, asymptotic designated objective.
The finite readers check exact scalar inequalities and certificates.
The analytic reductions are mathematical arguments for independent
review. They have not been formalized in Lean.

## Order of verification

1. [R6 rank representation](../round-6/DEATH_RANK_DUAL.md),
   [H38](../round-7/RANK7.md) and
   [H48](../round-9/SWAP9.md) supply the common binary model,
   old rank tightness, reweighting and inverse modulus.
   The last two clock facts apply to the attaining old history.
   The new trial can have atoms. Sorting protects a lower bound.
   H59–H61 are conditional on their stated rank or comparison
   hypotheses, independently of the global reduction.
2. [H54](../round-11/DUAL11.md) and
   [H55](../round-11/NEUTRAL11.md) fix the guard and window
   conventions. Read [H61 §§1–2](PRESSURE12.md) first for the new
   pressure bound. Then read [H59](DIAGONALS12.md), followed by
   [H60](SIX12.md), [the bridge](BRIDGE12.md) and
   [the bin estimate](RECOVERY12.md). The common slot dual is
   proved directly. The restriction to densities is part of the
   theorem. No maximizing primal density is required.
3. [Localized H61](PRESSURE12_WINDOWS.md) uses the
   [H52 measurable matching formula](../round-10/EXCHANGE10.md).
   [The clustered extension](PRESSURE12_DIAGONALS.md) uses
   the earlier parts of H59 and H60 only after those proofs are
   complete. Its bounds do not enter their proof.
4. [H62](PASSAGE12.md) uses the
   [marked comparison](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md),
   [original incidence price](../round-11/FOCUS11_CLOCK.md),
   [R10 strip bounds](../round-10/FOCUS10_CLOCK.md) and
   [R7 signed interpolation](../round-7/FOCUS7_CLOCK.md).
   [U+ and W](EXTENDED12.md) use only its untilted proof.
   The H61 sharpening of V uses only the trial version of the
   entropy inequality. It does not require an optimizer on V.
5. [H63](FOCUS12_RETENTION.md) uses a direct neighborhood split,
   [R10 retained ceilings](../round-10/FOCUS10_CLOCK.md) under
   **new** caps, and [R5 reweighting](../round-5/UNIFORM_DELETION.md).
   [The families](FOCUS12.md) use the
   [R11 structural screen list](../round-11/FOCUS11.md).
   This list concerns specified tests and does not quantify over
   arbitrary improvements of the previous arguments.
6. [The benchmark](../../e6-final/BENCHMARK.md) supplies the strict
   rational lower. For a deduction about every possible extremizer
   one would still need the global modeling and compactness chain
   in the [previous audit](../round-11/PROOF_DEPENDENCIES.md)
   and the [open implication](J1_FRONTIER_ROUND12.md). No transfer
   to arbitrary Betti continuations of a fixed designation is used.

## What was checked

| Reader | Scope |
|---|---|
| [diagonal12](diagonal12.py) | Midpoint collisions, exhaustive small contact-price arrays, weak tails, odd fractional cycle with overlapping roles and trimming |
| [bridge12](bridge12.py) | Four-slot covers, fifth payment, residual matching by cloning versus enumeration, time bins including ties |
| [pressure12](pressure12.py) | Rational pressure constants, stationary restricted trial, incidence and clone controls |
| [passage12](passage12.py) | Seven signed grid pairs, including two controls, and centered and uncentered V gaps |
| [extended12](extended12.py) | Four additional pairs, both orientations at 400 and 640, raw rational and upper ceiling |
| [focus12](focus12.py) | Exact binary centers and outward interval proof for all parameters in the family boxes |
| [focus12_retention](focus12_retention.py) | Six retained grid pairs, twelve smaller Python comparisons and exact reweighting |

Separate analytical readings checked the shared-slot proof, including
resampling with atom-bearing fibers, guard compatibility and the true
time comparison. The clock and family arguments were cross-checked
against one another, including both extensions, overlap extraction
and the stronger gaps. The incoming and outgoing readers share the
mathematical rate enclosures and inherited source generators. Agreement
tests implementations, with the continuous supersolution proof still
needed. All parent counterexamples are retained through the recursive
[replay](replay.py). In particular the H52 rational shortfall,
H57 equal moments, and earlier failures of weak gain comparisons
remain restrictions. No computation excludes a region through failure
to find a witness.
