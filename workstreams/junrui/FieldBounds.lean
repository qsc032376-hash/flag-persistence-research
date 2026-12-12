import Lean

-- In a square full-rank rational minor of order r and binary rank b,
-- deleting j rows and j columns leaves binary rank at least b - 2j.
theorem residual_nullity (r b j t : Nat)
    (hb : b ≤ r) (h : b ≤ t + 2 * j) :
    (r - j) - t ≤ (r - b) + j := by omega

-- Cancel the elementary binary factor after the Laplace bound.
theorem cancel_binary (c L j g excess : Nat)
    (bound : excess * 2^g ≤ c * L^j * 2^(g+j)) :
    excess ≤ c * (2*L)^j := by
  rw [Nat.pow_add, ← Nat.mul_assoc, Nat.mul_right_comm (c * L^j) (2^g) (2^j)] at bound
  rw [Nat.mul_comm excess, Nat.mul_comm _ (2^g)] at bound
  have hx := Nat.le_of_mul_le_mul_left bound (Nat.pow_pos (by decide : 0 < 2))
  rw [Nat.mul_comm 2 L, Nat.mul_pow, ← Nat.mul_assoc]
  exact hx

-- The search combines exact accumulated score, the next cap, and a tail bound.
theorem budget_step (past actual cap future tail ceiling : Nat)
    (stage : actual ≤ cap) (suffix : future ≤ tail)
    (budget : past + cap + tail ≤ ceiling) :
    past + actual + future ≤ ceiling := by omega

-- If the missing graph has no isolated vertex or two-vertex component,
-- the spanning-forest bound implies the rounded lower bound.
theorem missing_edges (n components holes : Nat)
    (size : 3 * components ≤ n) (forest : n ≤ holes + components) :
    (2*n + 2) / 3 ≤ holes := by omega
