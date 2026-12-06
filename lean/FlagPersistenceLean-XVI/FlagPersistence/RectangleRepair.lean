import Mathlib

namespace FlagPersistence

theorem rectangle_prefix_gain (h D : ℚ) :
    (h+D)*(h+D+1)/2-h*(h+1)/2-h*D = D*(D+1)/2 := by ring

theorem rectangle_repair_budget (q qk h D R E V : ℚ)
    (h1 : q ≤ h*(h+1)/2+h*D+h*R+E+V)
    (h2 : (h+D)*(h+D+1)/2+V ≤ qk) :
    q ≤ qk-D*(D+1)/2+h*R+E := by
  have hh := rectangle_prefix_gain h D
  linarith

theorem rectangle_internal_deletion (h I M : ℚ) (hI : 0 ≤ I) (hM : 0 ≤ M) :
    (h+I)*(h+I+1)/2-h*(h+1)/2+I*M ≤ I*(h+I+M+1/2) := by
  nlinarith [sq_nonneg I]

theorem rectangle_necessary_size (d i rho : ℚ)
    (h : d^2 ≤ i+(1-2*d)*rho) (hd : 0 ≤ d) (hr : 0 ≤ rho) :
    d^2-i ≤ rho := by
  have hp := mul_nonneg hd hr
  nlinarith

theorem rectangle_obstruction_loss (p c e : ℚ)
    (hp : 0 ≤ p) (hp1 : p ≤ 1) (hc : 0 ≤ c) (he : 0 ≤ e) (he1 : e ≤ 1) :
    c*e^2*(p/2+e/6) ≤ (2/3)*c*e^2 := by
  have h : p/2+e/6 ≤ 2/3 := by linarith
  have hm := mul_le_mul_of_nonneg_left h (mul_nonneg hc (sq_nonneg e))
  nlinarith

end FlagPersistence
