import Std

set_option autoImplicit false
namespace Eosphorus.Names

variable {M P : Type}

def SameGroups (a b : M → P) : Prop :=
  ∀ x y, a x = a y ↔ b x = b y

theorem relabel (a : M → P) (f : P → P)
    (inj : ∀ x y, f x = f y → x = y) :
    SameGroups a (fun x => f (a x)) := by
  intro x y
  exact ⟨fun h => congrArg f h, inj _ _⟩

-- Only preservation of within-group links is needed here.
theorem anchored (a b : M → P) (checked : M → Prop)
    (links : ∀ x y, a x = a y → b x = b y)
    (cover : ∀ x, ∃ y, checked y ∧ a y = a x)
    (sound : ∀ y, checked y → a y = b y) : a = b := by
  funext x
  obtain ⟨y, hy, h⟩ := cover x
  exact h.symm.trans ((sound y hy).trans (links y x h))

theorem uncovered (a : M → P) (checked : M → Prop) (x : M)
    (gap : ∀ y, checked y → a y ≠ a x)
    (fresh : P) (unused : ∀ z, a z ≠ fresh) :
    ∃ b, SameGroups a b ∧ (∀ y, checked y → a y = b y) ∧ a x ≠ b x := by
  classical
  refine ⟨fun z => if a z = a x then fresh else a z, ?_, ?_, ?_⟩
  · intro u v
    by_cases hu : a u = a x
    · by_cases hv : a v = a x
      · simp [hu, hv]
      · simp [hu, hv, Ne.symm hv, Ne.symm (unused v)]
    · by_cases hv : a v = a x
      · simp [hu, hv, unused u]
      · simp [hu, hv]
  · intro y hy
    simp [gap y hy]
  · simp [unused x]

end Eosphorus.Names
#print axioms Eosphorus.Names.relabel
#print axioms Eosphorus.Names.anchored
#print axioms Eosphorus.Names.uncovered
