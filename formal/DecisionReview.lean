import Std
namespace Eosphorus.DecisionReview

/-- Independent inclusive bounds on one clock. No claim about causality. -/
structure Window where
  lo : Nat
  hi : Nat
  valid : lo ≤ hi

def Fits (w : Window) (t : Nat) := w.lo ≤ t ∧ t ≤ w.hi

theorem certainly_before (r d : Window) :
    (∀ x y, Fits r x → Fits d y → x < y) ↔ r.hi < d.lo := by
  constructor
  · exact fun h => h r.hi d.lo ⟨r.valid, Nat.le_refl _⟩ ⟨Nat.le_refl _, d.valid⟩
  · rintro h x y ⟨_, hx⟩ ⟨hy, _⟩
    omega

theorem late_excludes_use (r d : Window) (late : d.hi < r.lo) :
    ¬ ∃ x y, Fits r x ∧ Fits d y ∧ x ≤ y := by
  rintro ⟨x,y,⟨hx,_⟩,⟨_,hy⟩,h⟩
  omega

/-- Identical observable bounds permit either value of the unobserved use bit. -/
def Compatible (r d : Window) (used : Bool) :=
  ∃ x y, Fits r x ∧ Fits d y ∧ (used = true → x ≤ y)

theorem prior_does_not_identify_use (r d : Window) (h : r.hi < d.lo) :
    Compatible r d true ∧ Compatible r d false := by
  constructor <;> exact ⟨r.hi,d.lo,⟨r.valid,Nat.le_refl _⟩,⟨Nat.le_refl _,d.valid⟩,fun _ => Nat.le_of_lt h⟩

#print axioms certainly_before
#print axioms late_excludes_use
#print axioms prior_does_not_identify_use
end Eosphorus.DecisionReview
