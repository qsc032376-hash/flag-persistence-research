import Lean

/-!
# Algebraic certificates for second-order rigidity

Each hypothesis in these inequalities is real input to a chronological or graph
argument. This source formalizes the scalar steps after those hypotheses hold.
It uses the Lean 4.24.0 distribution without external packages.
-/
namespace FlagPersistence.SecondOrder
open Lean.Grind Std
variable {R : Type} [CommRing R]

/-- Switching two ordered scores changes weighted reward by the gap product. -/
theorem switchFactor (a b u v : R) :
    (a*u + b*v) - (a*v + b*u) = (a-b)*(u-v) := by grind

/-- Conversion of density error to aspect error on the smaller-side branch. -/
theorem splitFactor (p a : R) :
    p*(1-p)-a*(1-a) = (p-a)*(1-p-a) := by grind

section Ordered
variable [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- A family of inversions of mass at least m with score separation g loses at least gm. -/
theorem inversionMargin (a b u v g m : R) (hg : 0 ≤ g) (hm : 0 ≤ m)
    (hab : g ≤ a-b) (huv : m ≤ u-v) :
    g*m ≤ (a*u + b*v) - (a*v + b*u) := by
  rw [switchFactor]
  have h₁ := OrderedRing.mul_le_mul_of_nonneg_right hab hm
  have h₂ := OrderedRing.mul_le_mul_of_nonneg_left huv (show 0 ≤ a-b by grind only)
  grind only

/-- If an ambiguous score band of width g costs at most Cg mass, taking
    m = 2Cg gives a quadratic bound on total inversion mass. -/
theorem inversionTail (C g m loss : R) (hc : 0 ≤ C) (hm : m = 2*C*g)
    (h : g*(m-C*g) ≤ loss) : m^2 ≤ 4*C*loss := by
  have hp : 0 ≤ 4*C := OrderedRing.mul_nonneg (by grind) hc
  have h₁ := OrderedRing.mul_le_mul_of_nonneg_left h hp
  have e : 4*C*(g*(m-C*g)) = m^2 := by rw [hm]; grind
  rw [e] at h₁
  exact h₁

/-- Curvature k and a Lipschitz coefficient L bound reoptimization of a scalar displacement x. -/
theorem optimizePerturbation (k x t L loss gain : R)
    (hk : 0 ≤ k) (ht : 0 ≤ t) (h₁ : k*x^2 ≤ loss) (h₂ : gain ≤ L*x) :
    4*k*(t*gain-loss) ≤ (t*L)^2 := by
  have ha := OrderedRing.mul_le_mul_of_nonneg_left h₂ ht
  have hsub : t*gain-loss ≤ t*(L*x)-k*x^2 := by grind only
  have hm := OrderedRing.mul_le_mul_of_nonneg_left hsub
    (OrderedRing.mul_nonneg (show (0:R) ≤ 4 by grind) hk)
  have sq : 0 ≤ (t*L-2*k*x)^2 := OrderedRing.sq_nonneg
  have e : (t*L)^2-4*k*(t*(L*x)-k*x^2)=(t*L-2*k*x)^2 := by grind
  have upper : 4*k*(t*(L*x)-k*x^2) ≤ (t*L)^2 := by
    apply OrderedAdd.sub_nonneg_iff.mp
    rw [e]
    exact sq
  grind only

/-- Fractional charging of two delay gains to a common loss, with a separate
    ordering regret. The cap sum w+v ≤ 1 prevents duplicate loss credits. -/
theorem chargeSharedLoss (g₁ g₂ w v h r : R) (hh : 0 ≤ h) (hr : 0 ≤ r)
    (h₁ : g₁ ≤ w*h) (h₂ : g₂ ≤ v*h) (budget : w+v ≤ 1) :
    g₁+g₂-h-r ≤ 0 := by
  have hm := OrderedRing.mul_le_mul_of_nonneg_right budget hh
  have e : (w+v)*h = w*h+v*h := by grind
  rw [e] at hm
  grind only

/-- If the delayed recovery is at most rho times the squared missing mass, the
    surviving rectangle penalty has two explicitly signed terms. Units are six
    times whole-graph score. -/
theorem rectangleResidual (s e rho gain : R) (hs : 0 ≤ s) (he : 0 ≤ e)
    (h : gain ≤ rho*(s*e)^2) :
    (3-rho)*(s*e)^2 ≤ 3*(s*e)^2 + s*e^3 - gain := by
  have hp : 0 ≤ s*(e*e^2) :=
    OrderedRing.mul_nonneg hs (OrderedRing.mul_nonneg he OrderedRing.sq_nonneg)
  have e₁ : s*(e*e^2)=s*e^3 := by grind
  rw [e₁] at hp
  have e₂ : (3-rho)*(s*e)^2 = 3*(s*e)^2-rho*(s*e)^2 := by grind
  rw [e₂]
  grind only

/-- Nonnegative off-diagonal interaction is absorbed by diagonal curvature
    while retaining the stated common modulus c on both scales. -/
theorem absorbTwoScales (p q r c x y : R)
    (hr : 0 ≤ r) (hp : c+r ≤ p) (hq : c+r ≤ q) :
    c*(x^2+y^2) ≤ p*x^2+q*y^2-2*r*x*y := by
  have hx := OrderedRing.mul_le_mul_of_nonneg_right hp (OrderedRing.sq_nonneg (a:=x))
  have hy := OrderedRing.mul_le_mul_of_nonneg_right hq (OrderedRing.sq_nonneg (a:=y))
  have hz := OrderedRing.mul_nonneg hr (OrderedRing.sq_nonneg (a:=x-y))
  have e : (c+r)*x^2+(c+r)*y^2-2*r*x*y = c*(x^2+y^2)+r*(x-y)^2 := by grind
  grind only


/-- Young's square-root allocation, including the zero-clock endpoint.
    The squared hypothesis avoids requiring a square-root operation. -/
theorem squareRootBudget (x m g d : R) (hx : 0 ≤ x) (hm : 0 ≤ m) (hg : 0 ≤ g)
    (bound : x^2 ≤ 2*m*g) : 2*d*(x-d*g) ≤ m := by
  by_cases hz : g=0
  · subst g
    have hpos : ¬ 0 < x := by
      intro h
      have hxx := OrderedRing.mul_pos h h
      have ex : x^2=x*x := by grind
      grind
    have ex : x=0 := by grind only
    rw [ex]
    grind
  · have hgp : 0 < g := by grind only
    have h2g : 0 < 2*g :=
      OrderedRing.mul_pos (show (0:R) < 2 by grind) hgp
    have hsq : 0 ≤ (x-2*d*g)^2 := OrderedRing.sq_nonneg
    have ef : 2*g*(m-2*d*(x-d*g)) = (x-2*d*g)^2+(2*m*g-x^2) := by grind
    have hnn : 0 ≤ 2*g*(m-2*d*(x-d*g)) := by rw [ef]; grind only
    by_cases goal : 2*d*(x-d*g) ≤ m
    · exact goal
    ·
      have hp : 0 < 2*d*(x-d*g)-m := by grind only
      have hn := OrderedRing.mul_pos h2g hp
      have ep : (2*g)*(2*d*(x-d*g)-m) = -(2*g*(m-2*d*(x-d*g))) := by grind
      grind only

/-- Convex allocation of the destroyed rectangle. The intersection is charged once. -/
theorem rectangleAllocation (u v gA gB w : R) (ha : 0 ≤ gA) (hb : 0 ≤ gB)
    (au : gA ≤ u) (bv : gB ≤ v) (hw : 0 ≤ w) (wo : w ≤ 1) :
    w*v*gA+(1-w)*u*gB ≤ v*gA+u*gB-gA*gB := by
  have h₁ := OrderedRing.mul_nonneg (OrderedRing.mul_nonneg
    (OrderedAdd.sub_nonneg_iff.mpr wo) ha) (OrderedAdd.sub_nonneg_iff.mpr bv)
  have h₂ := OrderedRing.mul_nonneg (OrderedRing.mul_nonneg hw hb)
    (OrderedAdd.sub_nonneg_iff.mpr au)
  have ef : (v*gA+u*gB-gA*gB)-(w*v*gA+(1-w)*u*gB) =
    (1-w)*gA*(v-gB)+w*gB*(u-gA) := by grind
  apply OrderedAdd.sub_nonneg_iff.mp
  rw [ef]
  grind only

end Ordered
end FlagPersistence.SecondOrder
#print axioms FlagPersistence.SecondOrder.switchFactor
#print axioms FlagPersistence.SecondOrder.splitFactor
#print axioms FlagPersistence.SecondOrder.inversionMargin
#print axioms FlagPersistence.SecondOrder.inversionTail
#print axioms FlagPersistence.SecondOrder.optimizePerturbation
#print axioms FlagPersistence.SecondOrder.chargeSharedLoss
#print axioms FlagPersistence.SecondOrder.rectangleResidual
#print axioms FlagPersistence.SecondOrder.absorbTwoScales

#print axioms FlagPersistence.SecondOrder.squareRootBudget
#print axioms FlagPersistence.SecondOrder.rectangleAllocation
