import Mathlib

namespace FlagPersistence

/-- A feasible nested pair is bounded by the sum of the separate capacities. -/
theorem nested_pair_le (s t c d : ℕ) (hs : s ≤ c) (ht : t ≤ d) : s+t ≤ c+d := by
  omega

/-- If at most k edges are removed from a later state, the sum of sizes
of the two nested states is bounded below by twice the later size minus k.
The witness construction supplying the removed edges is a separate lemma. -/
theorem nested_pair_lower (s t k : ℕ) (h : t ≤ s+k) : 2*t ≤ s+t+k := by
  omega

/-- Algebraic upper bound for the loss from dropping temporal compatibility. -/
theorem adjacent_capacity_gap (c d j k : ℕ) (hcd : c ≤ d)
    (hj : 2*d ≤ j+k) : c+d ≤ j+k := by
  omega

/-- A single monotone Riemann bin has a bounded error. -/
theorem snapshot_bin_gap (w lo hi : ℕ) (hw : 1 ≤ w) (h : lo ≤ hi) :
    (w-1)*lo + hi ≤ w*hi := by
  have he : w-1+1 = w := by omega
  calc
    (w-1)*lo+hi ≤ (w-1)*hi+hi := Nat.add_le_add_right (Nat.mul_le_mul_left _ h) _
    _ = (w-1+1)*hi := by ring
    _ = w*hi := by rw [he]

/-- Each bin's spread is bounded by the maximum width minus one times its
endpoint difference. The monotone endpoint telescoping is external. -/
theorem snapshot_weighted_gap (w W lo hi : ℕ) (hw : w ≤ W) :
    (w-1)*(hi-lo) ≤ (W-1)*(hi-lo) := by
  exact Nat.mul_le_mul_right _ (Nat.sub_le_sub_right hw 1)

/-- Normalized Mantel product bound (algebraic component). -/
theorem snapshot_mantel_product (h : ℚ) : h*(1/2-h) ≤ 1/16 := by
  nlinarith [sq_nonneg (h-1/4)]

end FlagPersistence
