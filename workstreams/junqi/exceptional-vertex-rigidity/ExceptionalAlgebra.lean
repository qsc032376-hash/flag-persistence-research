import Lean

/-!
# Algebra of the exception loss and the optimized second-order estimate

The joint high-degree argument uses the first factorization after multiplication by six.
The second-order argument applies `envelopeMajorant` with d > 0, t > 0, and
p = max j 0, then divides by 4 d t². The equality case has jt = 2d and j > 0.

Replay in this directory using the official Lean 4.24.0 release:

    lean -DwarningAsError=true -o /tmp/ExceptionalAlgebra.olean ExceptionalAlgebra.lean

This file imports the Lean standard distribution. The seven theorem declarations use
ordinary kernel-checked proof terms. The axiom reports below allow independent inspection.
The graph-theoretic, limit and analytic inputs to the two applications are in
HIGH_DEGREE_EXCEPTIONS.md §5 and SECOND_ORDER_ENVELOPE.md.
-/

namespace FlagPersistence.Exceptional
open Lean.Grind Std

/-- Six times the two-row rearrangement loss, before and after factoring. -/
theorem pairLossFactor {R : Type} [CommRing R] (s u i : R) :
    (s + u - i)^3 + i^3 - s^3 - u^3 = 3 * (s + u) * (s - i) * (u - i) := by
  grind

/-- The numerator of the completed-square gap in the second-order envelope. -/
theorem envelopeGapFactor {R : Type} [CommRing R] (d j t : R) :
    j^2 * t^2 - 4*d*(j*t-d) = (j*t-2*d)^2 := by
  grind

theorem envelopeGapAttained {R : Type} [CommRing R] (d j t : R) (h : j*t = 2*d) :
    j^2 * t^2 - 4*d*(j*t-d) = 0 := by
  rw [envelopeGapFactor, h]
  grind

section Ordered
variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R]
  [OrderedRing R]

theorem pairLossNonneg (s u i : R) (hi : 0 ≤ i) (hs : i ≤ s) (hu : i ≤ u) :
    0 ≤ (s + u - i)^3 + i^3 - s^3 - u^3 := by
  rw [pairLossFactor]
  apply OrderedRing.mul_nonneg
  · apply OrderedRing.mul_nonneg
    · apply OrderedRing.mul_nonneg
      · grind
      · grind
    · grind
  · grind

/-- Two positively sized nonoverlapping remainders force a strictly positive loss. -/
theorem pairLossPositive (s u i : R) (hi : 0 ≤ i) (hs : i < s) (hu : i < u) :
    0 < (s + u - i)^3 + i^3 - s^3 - u^3 := by
  rw [pairLossFactor]
  apply OrderedRing.mul_pos
  · apply OrderedRing.mul_pos
    · apply OrderedRing.mul_pos
      · grind
      · grind
    · grind
  · grind

theorem envelopeGapNonneg (d j t : R) : 0 ≤ j^2 * t^2 - 4*d*(j*t-d) := by
  rw [envelopeGapFactor]
  exact OrderedRing.sq_nonneg

/-- Clearing the two positive denominators in the positive-part envelope estimate.
Taking p = max j 0 gives exactly the scaled bound used in the proof. -/
theorem envelopeMajorant (d j t p : R) (hd : 0 ≤ d) (ht : 0 ≤ t) (h : j ≤ p) :
    4*d*(j*t-d) ≤ p^2*t^2 := by
  have factor : p^2*t^2 - 4*d*(j*t-d) = (p*t-2*d)^2 + ((4*d)*t)*(p-j) := by grind
  have hs : 0 ≤ (p*t-2*d)^2 := OrderedRing.sq_nonneg
  have hm : 0 ≤ ((4*d)*t)*(p-j) :=
    OrderedRing.mul_nonneg (OrderedRing.mul_nonneg (OrderedRing.mul_nonneg (by grind) hd) ht)
      (OrderedAdd.sub_nonneg_iff.mpr h)
  apply OrderedAdd.sub_nonneg_iff.mp
  rw [factor]
  grind only

end Ordered
end FlagPersistence.Exceptional

#print axioms FlagPersistence.Exceptional.pairLossFactor
#print axioms FlagPersistence.Exceptional.pairLossNonneg
#print axioms FlagPersistence.Exceptional.pairLossPositive
#print axioms FlagPersistence.Exceptional.envelopeGapFactor
#print axioms FlagPersistence.Exceptional.envelopeGapNonneg
#print axioms FlagPersistence.Exceptional.envelopeGapAttained

#print axioms FlagPersistence.Exceptional.envelopeMajorant
