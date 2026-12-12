import Lean

/-! Scalar algebra used in the ordinary mathematical attachment proofs. -/
namespace FlagPersistence.LowDegree
open Lean.Grind Std
variable {K : Type} [CommRing K]

theorem centeredPolynomial (B r G Z : K) :
    B - ((1-r)^4*(B-G) + 4*B*r*(1-r)^3 + Z)
      = (1-r)^4*G + B*(6*r^2-8*r^3+3*r^4)-Z := by grind

theorem delaySwitch (oldCount retained lost restored : K)
    (h : oldCount = retained + lost) :
    oldCount - (retained + restored) = lost-restored := by grind

/-- The sum of the prefix area and the largest possible fill receipts. -/
theorem doubledFillArea (h d : K) :
    (h-d)^2 + 2*(h-d)*d = h^2-d^2 := by grind

section
variable [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

theorem centeredEquivalence (B r G Z penalty : K) :
    (1-r)^4*(B-G)+4*B*r*(1-r)^3+Z ≤ B-penalty ↔
    Z ≤ (1-r)^4*G+B*(6*r^2-8*r^3+3*r^4)-penalty := by
  have e := centeredPolynomial B r G Z
  grind only

/-- A convex allocation can retain part of a common loss for each claim. -/
theorem reserveSharedLoss (m w x y : K) (hw : 0 ≤ w) (hu : w ≤ 1)
    (hx : x ≤ m) (hy : y ≤ m) : w*x+(1-w)*y ≤ m := by
  have h₁ := OrderedRing.mul_le_mul_of_nonneg_left hx hw
  have h₂ := OrderedRing.mul_le_mul_of_nonneg_left hy
    (show 0 ≤ 1-w by grind only)
  have e : w*m+(1-w)*m=m := by grind
  grind only

/-- The integrated lower Frechet bound with uniform missing marginals. -/
theorem inactiveMissing (d m sA sB fA fB : K)
    (h : d ≤ m+sA+sB) (ha : sA ≤ d*fA) (hb : sB ≤ d*fB) :
    d*(1-fA-fB) ≤ m := by
  have e : d*(1-fA-fB) = d-d*fA-d*fB := by grind
  grind only

/-- Absorbing the activity leak into regret and a squared cap. -/
theorem activityBudget (z k u : K)
    (h : u ≤ 2*k*z-z^2) : u ≤ k^2 := by
  have hp : 0 ≤ (z-k)^2 := OrderedRing.sq_nonneg
  have e : k^2-(2*k*z-z^2)=(z-k)^2 := by grind
  grind only

/-- An empty limiting root leaves a positive two-endpoint deficit. -/
theorem emptyFaceMargin (a b p : K) (hab : a+b=1) (hp : p ≤ a*b) :
    a^2 ≤ a-p := by
  have e : a^2=a-a*b := by rw [show b=1-a by grind only]; grind
  grind only

/-- At most two incidences per original internal pair can be charged. -/
theorem overlapCharge (s w₁ w₂ m₁ m₂ : K)
    (hs : s ≤ w₁+w₂) (ha : w₁ ≤ m₁) (hb : w₂ ≤ m₂) :
    s ≤ m₁+m₂ := by grind only

/-- Loss remaining after a core comparison and attachment remainder. -/
theorem retainedModulus (q B G r err target : K)
    (hq : q ≤ B-G-r+err) (h : target+err ≤ G+r) :
    q ≤ B-target := by grind only

/-- The actual edit is bounded by the aspect displacement plus twice the structural edit. -/
theorem localEditSquare (x y : K) : (x+2*y)^2 ≤ 2*x^2+8*y^2 := by
  have hs : 0 ≤ (x-2*y)^2 := OrderedRing.sq_nonneg
  have e : 2*x^2+8*y^2-(x+2*y)^2=(x-2*y)^2 := by grind
  apply OrderedAdd.sub_nonneg_iff.mp
  rw [e]
  exact hs

/-- Sharp balance of aspect curvature and missing edges in the limiting coefficient. -/
theorem sharpEditBalance (k x y : K) :
    k*(x+y)^2 ≤ (1+k)*(k*x^2+y^2) := by
  have hs : 0 ≤ (k*x-y)^2 := OrderedRing.sq_nonneg
  have e : (1+k)*(k*x^2+y^2)-k*(x+y)^2=(k*x-y)^2 := by grind
  apply OrderedAdd.sub_nonneg_iff.mp
  rw [e]
  exact hs

end
end FlagPersistence.LowDegree

#print axioms FlagPersistence.LowDegree.centeredPolynomial
#print axioms FlagPersistence.LowDegree.delaySwitch
#print axioms FlagPersistence.LowDegree.doubledFillArea
#print axioms FlagPersistence.LowDegree.centeredEquivalence
#print axioms FlagPersistence.LowDegree.reserveSharedLoss
#print axioms FlagPersistence.LowDegree.inactiveMissing
#print axioms FlagPersistence.LowDegree.activityBudget
#print axioms FlagPersistence.LowDegree.emptyFaceMargin
#print axioms FlagPersistence.LowDegree.overlapCharge
#print axioms FlagPersistence.LowDegree.retainedModulus
#print axioms FlagPersistence.LowDegree.localEditSquare
#print axioms FlagPersistence.LowDegree.sharpEditBalance
