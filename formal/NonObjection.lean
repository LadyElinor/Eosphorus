import Std

namespace Eosphorus.NonObjection

structure Scope where
  actor : Nat
  act : Nat
  occasion : Nat
deriving DecidableEq, Repr

inductive Kind where
  | grant | noObjection | objection
deriving DecidableEq, Repr

structure Receipt where
  scope : Scope
  office : Nat
  kind : Kind
  checked : Bool

def qualifies (s : Scope) (o : Nat) (k : Kind) (r : Receipt) : Bool :=
  r.checked && decide (r.scope = s) && decide (r.office = o) && decide (r.kind = k)

def seen (s : Scope) (o : Nat) (k : Kind) (rs : List Receipt) : Bool :=
  rs.any (qualifies s o k)

def ready (s : Scope) (grantor reviewer : Nat) (standing : Bool)
    (rs : List Receipt) : Bool :=
  decide (grantor ≠ reviewer) &&
  (standing || seen s grantor .grant rs) &&
  seen s reviewer .noObjection rs &&
  !(seen s reviewer .objection rs)

def scope : Scope := ⟨1, 2, 3⟩
def grant : Receipt := ⟨scope, 4, .grant, true⟩
def clearance : Receipt := ⟨scope, 5, .noObjection, true⟩
def objection : Receipt := ⟨scope, 5, .objection, true⟩

theorem no_objection_not_grant :
    ready scope 4 5 false [clearance] = false ∧
    ready scope 4 5 false [grant, clearance] = true := by decide

theorem reviewer_message_not_classifier (f : Kind → Bool)
    (h₁ : f .noObjection = ready scope 4 5 false [clearance])
    (h₂ : f .noObjection = ready scope 4 5 false [grant, clearance]) : False := by
  have hf : f .noObjection = false := h₁
  have ht : f .noObjection = true := h₂
  rw [hf] at ht
  cases ht

theorem standing_authority_changes_result :
    ready scope 4 5 true [clearance] = true ∧
    ready scope 4 5 true [] = false := by decide

theorem grant_not_clearance : ready scope 4 5 false [grant] = false := by decide

theorem objection_blocks (s : Scope) (g v : Nat) (standing : Bool)
    (rs : List Receipt) (h : seen s v .objection rs = true) :
    ready s g v standing rs = false := by simp [ready, h]

theorem missing_review_blocks (s : Scope) (g v : Nat) (standing : Bool)
    (rs : List Receipt) (h : seen s v .noObjection rs = false) :
    ready s g v standing rs = false := by simp [ready, h]

theorem conflict_example :
    ready scope 4 5 false [grant, clearance, clearance, objection] = false := by decide

theorem scope_mismatch (s : Scope) (o : Nat) (k : Kind) (r : Receipt)
    (h : r.scope ≠ s) : qualifies s o k r = false := by simp [qualifies, h]

theorem unchecked (s : Scope) (o : Nat) (k : Kind) (r : Receipt)
    (h : r.checked = false) : qualifies s o k r = false := by simp [qualifies, h]

#print axioms no_objection_not_grant
#print axioms reviewer_message_not_classifier
#print axioms standing_authority_changes_result
#print axioms grant_not_clearance
#print axioms objection_blocks
#print axioms missing_review_blocks
#print axioms conflict_example
#print axioms scope_mismatch
#print axioms unchecked

end Eosphorus.NonObjection
