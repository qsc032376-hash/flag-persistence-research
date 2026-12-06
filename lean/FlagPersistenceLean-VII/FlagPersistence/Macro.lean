import Mathlib

namespace FlagPersistence

/-- Algebraic identity for two competing nested schedules. The graph-theoretic
reduction to these schedules is proved separately in README-VII.md. -/
theorem macro_two_choices (s p q : ℚ) :
    max (s-p) (s-q) = s-min p q := by
  rcases le_total p q with h | h
  · rw [min_eq_left h, max_eq_left (by linarith)]
  · rw [min_eq_right h, max_eq_right (by linarith)]

/-- If each alternative incurs a positive loss, their best still incurs a loss. -/
theorem macro_strict_gap (s p q : ℚ) (hp : 0 < p) (hq : 0 < q) :
    max (s-p) (s-q) < s := by
  exact max_lt (by linarith) (by linarith)

/-- The equal-size path example's weighted capacity gap. -/
theorem macro_path_gap (r l m : ℚ) :
    l*(2*r^2)+m*(4*r^2-r) -
    ((2*l+3*m-min l m)*r^2+m*(r^2-r)) = min l m*r^2 := by
  ring

/-- Stability of a strict gap under a bounded approximation error. -/
theorem macro_robust_gap (c j loss err : ℚ) (h : j ≤ c-loss+err)
    (he : err ≤ loss/2) : j ≤ c-loss/2 := by
  linarith

/-- Dense rational witness (a,b,c,d,e) = (6,19,21,13,1)/60. -/
theorem macro_dense_witness :
    min ((120:ℚ)*(247+13-78)) (273*(78+21-max 21 13)) / 60^4
    = 1183/720000 := by norm_num

end FlagPersistence
