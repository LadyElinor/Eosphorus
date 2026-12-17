import Std

set_option autoImplicit false
namespace Eosphorus.Review

def Agree {I : Type} (first second : I → Bool) : Prop :=
  ∀ item, first item = second item

def Sound {I : Type} (truth verdict : I → Bool) : Prop :=
  ∀ item, verdict item = truth item

/-- Two matching evaluators can share the same error. Agreement supplies no
independent premise connecting either verdict to truth. -/
theorem agreement_does_not_establish_soundness :
    ∃ truth first second : Bool → Bool,
      Agree first second ∧ ¬ Sound truth first ∧ ¬ Sound truth second := by
  refine ⟨fun item => item, fun _ => false, fun _ => false, ?_, ?_, ?_⟩
  · intro item
    rfl
  · intro sound
    have wrong := sound true
    simp at wrong
  · intro sound
    have wrong := sound true
    simp at wrong

inductive Person where
  | frequent
  | single
deriving DecidableEq, Repr

def owner (item : Fin 4) : Person :=
  if item.val < 3 then .frequent else .single

def correct (item : Fin 4) : Bool :=
  item.val < 3

def Covered (person : Person) : Bool :=
  (List.ofFn fun item => decide (owner item = person) && correct item).any id

/-- Three correct occurrences out of four can coexist with no correct
occurrence for a person who appears once. -/
theorem three_of_four_correct :
    (List.ofFn correct).count true = 3 := by
  decide

theorem single_person_uncovered :
    Covered .single = false := by
  decide

end Eosphorus.Review
#print axioms Eosphorus.Review.agreement_does_not_establish_soundness
#print axioms Eosphorus.Review.three_of_four_correct
#print axioms Eosphorus.Review.single_person_uncovered
