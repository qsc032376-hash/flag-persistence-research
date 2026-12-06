import Mathlib

namespace FlagPersistence

/-- The worst possible same-class profile of a successful disjoint pair
has three vertices in one class, not four. -/
theorem triple_factor_le_two_pairs (t : ℚ) (ht : 0 ≤ t) (ht1 : t ≤ 1) :
    (1-t)*(1-2*t) ≤ (1-t)^2 := by
  have h := mul_le_mul_of_nonneg_left (show 1-2*t ≤ 1-t by linarith) (show 0 ≤ 1-t by linarith)
  nlinarith

/-- The triple-profile loss is at most three times the reciprocal sample size. -/
theorem triple_factor_loss (t : ℚ) : 1-3*t ≤ (1-t)*(1-2*t) := by
  nlinarith [sq_nonneg t]

/-- Algebraic union bound for a product of retained fractions. -/
theorem retention_union_bound {ι : Type*} (s : Finset ι) (q : ι → ℚ)
    (hq : ∀ i ∈ s, 0 ≤ q i ∧ q i ≤ 1) :
    1 - ∑ i ∈ s, q i ≤ ∏ i ∈ s, (1-q i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have hqi := hq i (Finset.mem_insert_self i s)
    have hs : ∀ j ∈ s, 0 ≤ q j ∧ q j ≤ 1 := fun j hj => hq j (Finset.mem_insert_of_mem hj)
    have hn : 0 ≤ ∑ j ∈ s, q j := Finset.sum_nonneg (fun j hj => (hs j hj).1)
    have hm := mul_le_mul_of_nonneg_left (ih hs) (show 0 ≤ 1-q i by linarith [hqi.2])
    have hp := mul_nonneg hqi.1 hn
    rw [Finset.sum_insert hi, Finset.prod_insert hi]
    nlinarith

/-- A positive retention factor turns a restricted score into an upper bound. -/
theorem refinement_recover_upper (P G Phi beta : ℚ) (hb : 0 < beta)
    (h : P+beta*(Phi-P) ≤ G) : Phi ≤ P+(G-P)/beta := by
  have h' : beta*(Phi-P) ≤ G-P := by linarith
  have hh : Phi-P ≤ (G-P)/beta := (le_div_iff₀ hb).2 (by linarith [h'])
  linarith

/-- The collision coefficient is at most 3/8 using Mantel's density bound. -/
theorem collision_coefficient_le (d h : ℚ) (hh : h ≤ 1/4) :
    d*(1-d)+h/2 ≤ 3/8 := by
  nlinarith [sq_nonneg (d-1/2)]

/-- Mass-proportional sample allocation controls the squared mass loss. -/
theorem allocation_term_le (w m R : ℚ) (hw : 0 ≤ w) (hm : 0 < m)
    (hR : 0 < R) (ha : R*w ≤ m) : w^2/m ≤ w/R := by
  apply (div_le_div_iff₀ hm hR).2
  nlinarith [mul_nonneg hw (sub_nonneg.mpr ha)]

/-- Summation of individual weighted collision bounds. -/
theorem collision_sum_le {ι : Type*} (s : Finset ι) (a b : ι → ℚ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ i ∈ s, b i ≤ 3/8) :
    (∑ i ∈ s, a i*b i) ≤ (3/8)*(∑ i ∈ s, a i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  calc
    a i*b i ≤ a i*(3/8) := mul_le_mul_of_nonneg_left (hb i hi) (ha i hi)
    _ = (3/8)*a i := by ring

end FlagPersistence
