import Mathlib

namespace FlagPersistence

-- Algebraic lemmas only. Graph counting proofs are in README-XIV.md.
theorem slack_cut_budget (I D sigma : ℚ) (hI : I = sigma)
    (hD : D = 2*sigma) : I+D = 3*sigma := by
  linarith

theorem slack_root_weight (s n : ℚ) : (n-s)*s = n*s-s^2 := by
  ring

theorem slack_core_cross (t c a g cross cap : ℚ)
    (h1 : 2*t ≤ 2*c+a+g+cross) (h2 : cross ≤ cap) :
    2*t ≤ 2*c+a+g+cap := by
  linarith

theorem slack_average_error (i d sigma : ℚ)
    (hi : i = sigma) (hd : d = 2*sigma) :
    (5/8)*i+(1/4)*d = (9/8)*sigma := by
  linarith

theorem slack_density_exclusion :
    (17424306925743 : ℚ)/400000000000000 < (437272 : ℚ)/10000000 := by
  norm_num

end FlagPersistence
