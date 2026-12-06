import Mathlib

namespace FlagPersistence

-- Algebraic consequences only; the graph counting statements are in README-XIII.
theorem degree_slack_sum_bound (h n D : ℚ)
    (hD : 4*h^2 ≤ n*D) : n*(n*h-D) ≤ n^2*h-4*h^2 := by
  nlinarith

theorem support_matching_mantel (k s L : ℚ)
    (hL : L ≤ k*(s-k)) : L ≤ s^2/4 := by
  nlinarith [sq_nonneg (s-2*k)]

theorem support_budget_uniform (h e s d : ℚ) (hh : h ≤ 1/4) :
    min (h+e*s) (1-d-h) ≤ min (1/4+e*s) ((1-d+e*s)/2) := by
  apply le_min
  · exact le_trans (min_le_left _ _) (by linarith)
  · have h1 := min_le_left (h+e*s) (1-d-h)
    have h2 := min_le_right (h+e*s) (1-d-h)
    linarith

theorem support_tail_cap (E U L r : ℚ) (hr : 0 ≤ r)
    (hE : L ≤ E) (hU : L ≤ U+r) : L ≤ min E U+r := by
  rcases le_total E U with h | h
  · rw [min_eq_left h]
    linarith
  · rw [min_eq_right h]
    exact hU

theorem support_crossing_monotone (a b s : ℚ)
    (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ s/2) :
    a*(s-a) ≤ b*(s-b) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ s-a-b by linarith)]

theorem support_tail_exclusion :
    (400306206491 : ℚ)/9216000000000 + (49/100)*(23/10000)/4 < (437272 : ℚ)/10000000 := by
  norm_num

end FlagPersistence
