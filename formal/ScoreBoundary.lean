import Std

namespace Eosphorus.ScoreBoundary

/-- Agreement in weak order includes ties. It does not identify magnitudes. -/
def SameOrder {α : Type} (first second : α → Int) : Prop :=
  ∀ a b, first a ≤ first b ↔ second a ≤ second b

def SameThreshold {α : Type} (first second : α → Int) (cut : Int) : Prop :=
  ∀ a, cut ≤ first a ↔ cut ≤ second a

theorem translation_preserves_order {α : Type} (score : α → Int) (shift : Int) :
    SameOrder score (fun a => score a + shift) := by
  intro a b
  change score a ≤ score b ↔ score a + shift ≤ score b + shift
  omega

theorem shift_threshold_with_score {α : Type} (score : α → Int)
    (cut shift : Int) (a : α) :
    cut ≤ score a ↔ cut + shift ≤ score a + shift := by
  omega

/-- Agreement at every integer threshold fixes a supplied integer score. -/
theorem all_thresholds_fix_scores {α : Type} (first second : α → Int)
    (agree : ∀ cut, SameThreshold first second cut) (a : α) :
    first a = second a := by
  have forward : first a ≤ second a := (agree (first a) a).mp (Int.le_refl _)
  have backward : second a ≤ first a := (agree (second a) a).mpr (Int.le_refl _)
  omega

def first : Bool → Int
  | true => 82
  | false => 76

def second (a : Bool) : Int := first a - 10

theorem same_order_opposite_eligibility :
    SameOrder first second ∧ ¬ SameThreshold first second 80 := by
  constructor
  · exact translation_preserves_order first (-10)
  · intro agreement
    have impossible := (agreement true).mp (by decide)
    exact (by decide : ¬ (80 ≤ second true)) impossible

/-- Output containment in the effective scope is not enough on its own. -/
def Contained {α : Type} (output scope : α → Prop) : Prop :=
  ∀ a, output a → scope a

theorem scope_transfer {α : Type} (output effective intended : α → Prop)
    (inside : Contained output effective)
    (bound : Contained effective intended) : Contained output intended := by
  intro a h
  exact bound a (inside a h)

theorem unfiltered_fallback_counterexample :
    Contained (fun a : Bool => a = false) (fun _ => True) ∧
    ¬ Contained (fun a : Bool => a = false) (fun a => a = true) := by
  constructor
  · intro a h
    trivial
  · intro contained
    have impossible := contained false rfl
    cases impossible

#print axioms scope_transfer
#print axioms unfiltered_fallback_counterexample

#print axioms translation_preserves_order
#print axioms shift_threshold_with_score
#print axioms all_thresholds_fix_scores
#print axioms same_order_opposite_eligibility

end Eosphorus.ScoreBoundary
