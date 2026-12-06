import Mathlib

namespace FlagPersistence

theorem rectangle_coefficient (a b c e : ℚ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (he : 0 ≤ e)
    (hs : a+b+c+e = 1) :
    (a+b)^2 - (a^2+b^2)/2 + (c+e)*(a+b) + c*e/2 + (c^2+e^2)/3 ≤ 3/4 := by
  have hce : 0 ≤ c*e := mul_nonneg hc he
  have hprod : 0 ≤ (c+e)*(a+b) := mul_nonneg (add_nonneg hc he) (add_nonneg ha hb)
  have hsq := sq_nonneg (a-b)
  have heq : (a+b+c+e)^2 = 1 := by rw [hs]; norm_num
  nlinarith

theorem rectangle_linear_error (phi B ce D theta core sigma : ℚ)
    (ht : 0 < theta) (hk : 0 < core)
    (h1 : phi ≤ B + 3/4*ce) (h2 : theta*ce ≤ D)
    (h3 : core*D ≤ sigma) :
    theta*core*(phi-B) ≤ 3/4*sigma := by
  have h4 := mul_le_mul_of_nonneg_left h1 (le_of_lt (mul_pos ht hk))
  have h5 := mul_le_mul_of_nonneg_left h2 (le_of_lt hk)
  nlinarith

theorem rectangle_variance (a c e : ℚ) :
    c*(a+c+e)^2 + e*a^2 = (c+e)*((a+c)^2+c*e) := by
  ring

end FlagPersistence
