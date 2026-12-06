import Mathlib

namespace FlagPersistence

-- Algebraic lemmas supporting the live-support proof (not the graph formalization).
theorem live_support_conflict (lu lv mu mv : ℚ)
    (hu : mu < lu) (hv : mv < lv) (h₁ : lu ≤ mv) (h₂ : lv ≤ mu) : False := by
  linarith

theorem live_rectangle_count (k x y m L : ℚ)
    (hk : k ≤ x) (hm : 0 ≤ m) (hL : L ≤ k*m + (x-k)*y) :
    k*y ≤ x*y - L + x*m := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) hm]

theorem live_budget_merge (D a b c d M p q r s : ℚ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hp : p ≤ M) (hq : q ≤ M) (hr : r ≤ M) (hs : s ≤ M)
    (hD : D = a+b+c+d) : a*p+b*q+c*r+d*s ≤ D*M := by
  nlinarith [mul_nonneg ha (sub_nonneg.mpr hp), mul_nonneg hb (sub_nonneg.mpr hq),
    mul_nonneg hc (sub_nonneg.mpr hr), mul_nonneg hd (sub_nonneg.mpr hs)]

theorem live_budget_two_branches (K R e Lc D : ℚ)
    (hK : 0 ≤ K) (hR : 1 ≤ R) (hD : 0 ≤ D) (he : D ≤ e) :
    -Lc*K + D*max (K+R-1) (2*K-1) ≤
      max (-(Lc-e)*K+e*(R-1)) (-(Lc-2*e)*K-e) := by
  rcases le_total (K+R-1) (2*K-1) with h | h
  · rw [max_eq_right h]
    apply le_trans _ (le_max_right _ _)
    have hc : 0 ≤ 2*K-1 := by linarith
    nlinarith [mul_nonneg (sub_nonneg.mpr he) hc]
  · rw [max_eq_left h]
    apply le_trans _ (le_max_left _ _)
    have hc : 0 ≤ K+R-1 := by linarith
    nlinarith [mul_nonneg (sub_nonneg.mpr he) hc]

end FlagPersistence
