import Std

namespace Eosphorus.QuestionAgreement

structure Assignment where
  questionRevision : Nat
  actor : Nat
  act : Nat
  object : Nat
  cutoff : Nat
  packetRevision : Nat
  rubricRevision : Nat
deriving DecidableEq, Repr

inductive Label where
  | supported | excluded | unresolved | conflict
deriving DecidableEq, Repr

structure Reading where
  assignment : Assignment
  reader : Nat
  label : Label
deriving DecidableEq, Repr

inductive Status where
  | agree | disagree | missing
deriving DecidableEq, Repr

def compare (target : Assignment) (left right : Nat)
    (a b : Option Reading) : Status :=
  match a, b with
  | some x, some y =>
    if left ≠ right ∧ x.reader = left ∧ y.reader = right ∧
        x.assignment = target ∧ y.assignment = target then
      if x.label = y.label then .agree else .disagree
    else .missing
  | _, _ => .missing

theorem absent_left (target : Assignment) (l r : Nat) (b : Option Reading) :
    compare target l r none b = .missing := by cases b <;> rfl

theorem changed_assignment (target : Assignment) (l r : Nat) (a b : Reading)
    (h : a.assignment ≠ target) :
    compare target l r (some a) (some b) = .missing := by
  simp [compare, h]

theorem same_reader_not_pair (target : Assignment) (r : Nat) (a b : Reading) :
    compare target r r (some a) (some b) = .missing := by simp [compare]

def earlier : Assignment := ⟨1, 2, 3, 4, 10, 5, 6⟩
def later : Assignment := { earlier with questionRevision := 7, cutoff := 20 }
def oldA : Reading := ⟨earlier, 1, .excluded⟩
def oldB : Reading := ⟨earlier, 2, .excluded⟩
def newA : Reading := ⟨later, 1, .supported⟩
def newB : Reading := ⟨later, 2, .supported⟩
def contraryB : Reading := ⟨later, 2, .unresolved⟩

theorem old_pair_not_revised_pair :
    compare earlier 1 2 (some oldA) (some oldB) = .agree ∧
    compare later 1 2 (some oldA) (some oldB) = .missing := by decide

theorem revised_readings_can_agree_or_disagree :
    compare later 1 2 (some newA) (some newB) = .agree ∧
    compare later 1 2 (some newA) (some contraryB) = .disagree := by decide

theorem prior_status_not_classifier (f : Status → Status)
    (h₁ : f (compare earlier 1 2 (some oldA) (some oldB)) =
      compare later 1 2 (some newA) (some newB))
    (h₂ : f (compare earlier 1 2 (some oldA) (some oldB)) =
      compare later 1 2 (some newA) (some contraryB)) : False := by
  have h : Status.agree = Status.disagree := h₁.symm.trans h₂
  cases h

theorem unresolved_labels_can_agree :
    compare later 1 2 (some ⟨later, 1, .unresolved⟩)
      (some ⟨later, 2, .unresolved⟩) = .agree := by decide

#print axioms absent_left
#print axioms changed_assignment
#print axioms same_reader_not_pair
#print axioms old_pair_not_revised_pair
#print axioms revised_readings_can_agree_or_disagree
#print axioms prior_status_not_classifier
#print axioms unresolved_labels_can_agree

end Eosphorus.QuestionAgreement
