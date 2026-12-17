import Std

set_option autoImplicit false
namespace Eosphorus.TypedCoherence

/-- An odd cycle cannot be colored by two values. -/
theorem binary_triangle_impossible (a b c : Bool) :
    ¬ (a ≠ b ∧ b ≠ c ∧ a ≠ c) := by
  cases a <;> cases b <;> cases c <;> decide

/-- The same triangle has a witness in a three-element domain. -/
theorem ternary_triangle_possible :
    ∃ a b c : Fin 3, a ≠ b ∧ b ≠ c ∧ a ≠ c := by
  exact ⟨0, 1, 2, by decide⟩

/-- Pointwise bound, hence also a bound on the expected sum under any joint law. -/
def disagreements (a b c : Bool) : Nat :=
  (if a ≠ b then 1 else 0) + (if b ≠ c then 1 else 0) +
    (if a ≠ c then 1 else 0)

theorem disagreement_bound (a b c : Bool) :
    disagreements a b c ≤ 2 := by
  cases a <;> cases b <;> cases c <;> decide

/-- A map into a shared codomain is not an identity assertion in its domain.
This is a toy many-to-one map, not a metaphysics of divine persons. -/
inductive Person where
  | first | second | third
  deriving DecidableEq

def sharedLabel (_ : Person) : Unit := ()

theorem typed_shared_label :
    Person.first ≠ Person.second ∧ Person.second ≠ Person.third ∧
    Person.first ≠ Person.third ∧
    sharedLabel Person.first = sharedLabel Person.second ∧
    sharedLabel Person.second = sharedLabel Person.third := by decide

theorem ordinary_identity_collapse {α : Type} (a b g : α)
    (ha : a = g) (hb : b = g) : a = b :=
  ha.trans hb.symm

end Eosphorus.TypedCoherence

#print axioms Eosphorus.TypedCoherence.binary_triangle_impossible
#print axioms Eosphorus.TypedCoherence.ternary_triangle_possible
#print axioms Eosphorus.TypedCoherence.disagreement_bound
#print axioms Eosphorus.TypedCoherence.typed_shared_label
#print axioms Eosphorus.TypedCoherence.ordinary_identity_collapse
