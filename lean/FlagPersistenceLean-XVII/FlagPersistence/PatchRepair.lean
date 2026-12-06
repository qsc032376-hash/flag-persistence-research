import Mathlib

namespace FlagPersistence

-- The dropped-event and retained-event estimates enter the objective only once.
theorem patch_repair_arithmetic (q qJ h D R E M loss : ℚ)
    (h1 : q - qJ ≤ -D*(D+1)/2 - loss + h*R + M*E)
    (hl : 0 ≤ loss) :
    q ≤ qJ - D*(D+1)/2 + h*R + M*E := by linarith

theorem patch_signed_comparison (q qJ h D R E M : ℚ)
    (h1 : q ≤ qJ - D*(D+1)/2 + h*R + M*E)
    (hs : h*R + M*E < D*(D+1)/2) : q < qJ := by linarith

theorem patch_uniform_error (h M n r s t R E : ℚ)
    (hh : 0 ≤ h) (hM : 0 ≤ M)
    (hR : R ≤ n*s*r) (hE : E ≤ 2*n*t*r) :
    h*R + M*E ≤ n*r*(h*s + 2*M*t) := by
  have h1 := mul_le_mul_of_nonneg_left hR hh
  have h2 := mul_le_mul_of_nonneg_left hE hM
  calc
    h*R + M*E ≤ h*(n*s*r)+M*(2*n*t*r) := add_le_add h1 h2
    _ = n*r*(h*s + 2*M*t) := by ring

theorem patch_asymptotic_loss_arithmetic (d σ eps B q : ℚ)
    (hd : 0 ≤ d) (hs : 0 ≤ σ) (hds : σ ≤ d)
    (h : q ≤ B - d^2/2 + eps) : q ≤ B - σ^2/2 + eps := by
  have hp := mul_nonneg (sub_nonneg.mpr hds) (add_nonneg hd hs)
  nlinarith

end FlagPersistence
