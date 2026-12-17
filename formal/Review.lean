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

inductive Verdict where
  | positive
  | negative
  | unknown
  | conflict
deriving DecidableEq, Repr

/-- One fixed record can contain ordinary evidence and evidence marked more
specific. The model does not decide which class ought to control. -/
structure Evidence where
  ordinaryFor : Bool
  ordinaryAgainst : Bool
  specificFor : Bool
  specificAgainst : Bool
deriving DecidableEq, Repr

def readSides (forClaim againstClaim : Bool) : Verdict :=
  if forClaim && againstClaim then .conflict
  else if forClaim then .positive
  else if againstClaim then .negative
  else .unknown

/-- The open policy reads every entered side. -/
def openRead (e : Evidence) : Verdict :=
  readSides (e.ordinaryFor || e.specificFor)
    (e.ordinaryAgainst || e.specificAgainst)

/-- This compatibility policy lets a specific entry override ordinary ones.
It is a policy about the record, not a new observation. -/
def specificRead (e : Evidence) : Verdict :=
  if e.specificFor || e.specificAgainst then
    readSides e.specificFor e.specificAgainst
  else
    readSides e.ordinaryFor e.ordinaryAgainst

/-- Equal evidence can yield conflict or a positive verdict when the readout
policy changes. A benchmark score therefore includes the policy it rewards. -/
theorem same_evidence_different_policy :
    ∃ e : Evidence, openRead e = .conflict ∧ specificRead e = .positive := by
  exact ⟨⟨true, true, true, false⟩, rfl, rfl⟩

def correctCount (answers : List Bool) : Nat :=
  answers.count true

/-- Removing the only failed item makes the selected score perfect without
changing that item or repairing the evaluator. The two denominators differ. -/
theorem deletion_can_perfect_selected_score :
    correctCount [true, true, true, false] = 3 ∧
    correctCount [true, true, true] = 3 ∧
    [true, true, true].length < [true, true, true, false].length := by
  decide

end Eosphorus.Review
#print axioms Eosphorus.Review.agreement_does_not_establish_soundness
#print axioms Eosphorus.Review.three_of_four_correct
#print axioms Eosphorus.Review.single_person_uncovered
#print axioms Eosphorus.Review.same_evidence_different_policy
#print axioms Eosphorus.Review.deletion_can_perfect_selected_score
