import Std

namespace Eosphorus.ScopedDenial

/-- Supplied assessments of occurrence in one part of a stipulated partition.
    An unresolved or unverified observation is not absence. -/
inductive Status where
  | absent | present | unknown
  deriving DecidableEq, Repr

/-- The broad scope is the disjoint union of the retained and omitted parts.
    Membership, partition validity and evidentiary adequacy are external. -/
def broad (retained omitted : Status) : Status :=
  match retained, omitted with
  | .present, _ | _, .present => .present
  | .absent, .absent => .absent
  | _, _ => .unknown

theorem broad_absence_iff (r o : Status) :
    broad r o = .absent ↔ r = .absent ∧ o = .absent := by
  cases r <;> cases o <;> decide

theorem broad_presence_iff (r o : Status) :
    broad r o = .present ↔ r = .present ∨ o = .present := by
  cases r <;> cases o <;> decide

theorem omitted_counterexample (r : Status) :
    broad r .present = .present := by cases r <;> rfl

theorem unchecked_complement_not_absence :
    broad .absent .unknown = .unknown := by rfl

theorem retained_absence_all_outcomes (s : Status) :
    ∃ o : Status, broad .absent o = s := by
  exact ⟨s, by cases s <;> rfl⟩

theorem no_retained_only_classifier (f : Status → Status)
    (h₁ : f .absent = broad .absent .absent)
    (h₂ : f .absent = broad .absent .present) : False := by
  have impossible : Status.absent = Status.present := h₁.symm.trans h₂
  cases impossible

theorem order_independent (r o : Status) : broad r o = broad o r := by
  cases r <;> cases o <;> rfl

#print axioms broad_absence_iff
#print axioms broad_presence_iff
#print axioms omitted_counterexample
#print axioms unchecked_complement_not_absence
#print axioms retained_absence_all_outcomes
#print axioms no_retained_only_classifier
#print axioms order_independent

end Eosphorus.ScopedDenial
