import Mathlib
namespace FlagPersistence

/-- Algebraic reduction for the two branches of the C5 capacity comparison. -/
theorem cycle_gap_two_branches (base l m p q : ℚ) :
    base + l*p + m*max p q -
      max (base+l*p+m*p) (base+m*q) = min (m*(max p q-p)) (l*p+m*(max p q-q)) := by
  rcases le_total (base+l*p+m*p) (base+m*q) with h | h
  · rw [max_eq_right h, min_eq_right (by linarith)]
    ring
  · rw [max_eq_left h, min_eq_left (by linarith)]
    ring

/-- A nonnegative pair loss is bounded by the available deficits. -/
theorem gap_pair_packing (a b c x y z : ℚ)
    (hxy : x ≤ a+b) (hxz : y ≤ a+c) (hyz : z ≤ b+c) :
    (x+y+z)/2 ≤ a+b+c := by linarith

/-- One fractional packing step, used before summing over stage subsets. -/
theorem gap_packing_scale (g d t : ℚ) (h : g ≤ d) (ht : 0 ≤ t) :
    t*g ≤ t*d := mul_le_mul_of_nonneg_left h ht

/-- No positive loss is forced when the alternative suffix weights tie. -/
theorem cycle_equal_branch_gap (l m p : ℚ) (h : 0 ≤ l*p) :
    min (l*p) (m*max 0 (p-p)) = 0 := by
  simp [min_eq_right h]

end FlagPersistence
