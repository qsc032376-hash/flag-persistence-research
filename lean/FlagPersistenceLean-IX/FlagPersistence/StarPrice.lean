import Mathlib
namespace FlagPersistence

/-- The three relaxation losses telescope without double counting. -/
theorem star_gap_telescope (s t p j : ℚ) :
    s-j = (s-t)+(t-p)+(p-j) := by ring

theorem star_gap_nonnegative (s t p j : ℚ)
    (hst : t ≤ s) (htp : p ≤ t) (hpj : j ≤ p) :
    0 ≤ s-t ∧ 0 ≤ t-p ∧ 0 ≤ p-j := by
  exact ⟨sub_nonneg.mpr hst, sub_nonneg.mpr htp, sub_nonneg.mpr hpj⟩

/-- Pairwise edge-end consistency cancels arbitrary signed prices. -/
theorem star_price_cancel (a b p x y : ℚ) (h : x = y) :
    (a-p*x)+(b+p*y) = a+b := by rw [h]; ring

/-- A certified nonnegative cut price preserves an upper bound. -/
theorem star_cut_price (a b p x : ℚ) (hx : x ≤ b) (hp : 0 ≤ p) :
    a ≤ a-p*x+p*b := by
  have hh := mul_le_mul_of_nonneg_left hx hp
  linarith

/-- Seven cyclic exclusion inequalities imply the integer odd-cycle cut. -/
theorem star_seven_cycle (a b c d e f g : ℕ)
    (h0 : a+b ≤ 1) (h1 : b+c ≤ 1) (h2 : c+d ≤ 1)
    (h3 : d+e ≤ 1) (h4 : e+f ≤ 1) (h5 : f+g ≤ 1)
    (h6 : g+a ≤ 1) : a+b+c+d+e+f+g ≤ 3 := by omega

end FlagPersistence
