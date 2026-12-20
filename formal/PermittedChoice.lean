import Std

namespace Eosphorus.PermittedChoice

inductive Verdict where
  | permitted | barred | unresolved
deriving DecidableEq, BEq, Repr

inductive Result where
  | notPermitted | unresolved | nonUnique | onlyInScope
deriving DecidableEq, Repr

/-- All alternatives are distinct from the choice, under fixed assessment
criteria. Completeness of the alternative scope is an external premise. -/
def assess (chosen : Verdict) (alternatives : List Verdict)
    (checked : Bool) : Result :=
  match chosen with
  | .barred => .notPermitted
  | .unresolved => .unresolved
  | .permitted =>
    if alternatives.contains .permitted then .nonUnique
    else if checked && alternatives.all (· == .barred) then .onlyInScope
    else .unresolved

theorem barred_choice (xs : List Verdict) (checked : Bool) :
    assess .barred xs checked = .notPermitted := rfl

theorem unknown_choice (xs : List Verdict) (checked : Bool) :
    assess .unresolved xs checked = .unresolved := rfl

theorem known_alternative_defeats_uniqueness (xs : List Verdict) (checked : Bool)
    (h : xs.contains .permitted = true) :
    assess .permitted xs checked = .nonUnique := by
  simp [assess, h]

theorem missing_scope_blocks (xs : List Verdict)
    (h : xs.contains .permitted = false) :
    assess .permitted xs false = .unresolved := by
  simp [assess, h]

theorem only_requires_scope (xs : List Verdict) (checked : Bool)
    (h : assess .permitted xs checked = .onlyInScope) :
    checked = true := by
  cases hc : xs.contains .permitted <;> cases checked <;>
    simp [assess, hc] at h ⊢

theorem only_requires_all_barred (xs : List Verdict)
    (h : assess .permitted xs true = .onlyInScope) :
    xs.all (· == .barred) = true := by
  cases hc : xs.contains .permitted <;>
    cases ha : xs.all (· == Verdict.barred) <;>
    simp [assess, hc, ha] at h ⊢

theorem same_permission_different_necessity :
    assess .permitted [.barred] true = .onlyInScope ∧
    assess .permitted [.permitted] true = .nonUnique ∧
    assess .permitted [.unresolved] true = .unresolved := by decide

theorem empty_scope_boundary :
    assess .permitted [] true = .onlyInScope ∧
    assess .permitted [] false = .unresolved := by decide

#print axioms barred_choice
#print axioms unknown_choice
#print axioms known_alternative_defeats_uniqueness
#print axioms missing_scope_blocks
#print axioms only_requires_scope
#print axioms only_requires_all_barred
#print axioms same_permission_different_necessity
#print axioms empty_scope_boundary

end Eosphorus.PermittedChoice
