import Lean

-- After clearing denominators, combine P <= a + b W and c W <= Q.
theorem combine (P W Q a b c : Nat)
    (h : P ≤ a + b * W) (g : c * W ≤ Q) :
    c * P ≤ c * a + b * Q := by
  apply Nat.le_trans (Nat.mul_le_mul_left c h)
  rw [Nat.mul_add, Nat.mul_left_comm c b W]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left b g) _

-- At most one homology dimension at the penultimate possible layer.
theorem extension_exclusion (past t last : Nat) (ht : t ≤ 66)
    (h : past + (67 - t) * last + min 1 last ≤ 752) :
    past + (66 - t + 1) * last + min 1 last < 756 := by
  have eq : 66 - t + 1 = 67 - t := by omega
  rw [eq]
  omega

-- Uniform normal-order exclusion, provided a common lower witness.
theorem field_exclusion (p q w cap : Nat)
    (attain : w ≤ p) (strict : cap < w)
    (dichotomy : p ≤ cap ∨ p ≤ q) (base : q ≤ p) : p = q := by
  omega
