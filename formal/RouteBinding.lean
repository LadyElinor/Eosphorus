import Std

set_option autoImplicit false
namespace Eosphorus.RouteBinding

/-- All identifiers are externally resolved. States designate exact
    versions of the scoped object at a handoff. -/
structure Leg where
  src : Nat
  dst : Nat
  caseId : Nat
  issue : Nat
  before : Nat
  after : Nat
  start : Nat
  finish : Nat
  checked : Bool
  deriving DecidableEq

def linked (a b : Leg) : Prop :=
  a.dst = b.src

def bound (a b : Leg) : Prop :=
  linked a b ∧ a.caseId = b.caseId ∧ a.issue = b.issue ∧
  a.after = b.before ∧ a.start ≤ a.finish ∧
  a.finish ≤ b.start ∧ b.start ≤ b.finish ∧
  a.checked = true ∧ b.checked = true

theorem bound_implies_linked (a b : Leg) (h : bound a b) :
    linked a b := h.1

theorem bound_same_scope (a b : Leg) (h : bound a b) :
    a.caseId = b.caseId ∧ a.issue = b.issue := ⟨h.2.1, h.2.2.1⟩

theorem bound_same_state (a b : Leg) (h : bound a b) :
    a.after = b.before := h.2.2.2.1

theorem bound_order (a b : Leg) (h : bound a b) :
    a.finish ≤ b.start := h.2.2.2.2.2.1

theorem bound_checked (a b : Leg) (h : bound a b) :
    a.checked = true ∧ b.checked = true := h.2.2.2.2.2.2.2

def a : Leg := ⟨0,1,7,8,10,11,1,2,true⟩
def b : Leg := ⟨1,2,7,8,11,12,3,4,true⟩
def otherCase : Leg := { b with caseId := 9 }
def otherIssue : Leg := { b with issue := 9 }
def otherState : Leg := { b with before := 13 }
def overlap : Leg := { b with start := 1 }

theorem accepted_example : bound a b := by
  simp [bound, linked, a, b]

theorem linked_not_bound :
    linked a otherCase ∧ ¬ bound a otherCase ∧
    linked a otherIssue ∧ ¬ bound a otherIssue ∧
    linked a otherState ∧ ¬ bound a otherState ∧
    linked a overlap ∧ ¬ bound a overlap := by
  simp [bound, linked, a, b, otherCase, otherIssue, otherState, overlap]

/-- Even the identical case, issue and projected office path do not
    determine the compatibility of the intermediate state. -/
def projection (x y : Leg) : (Nat × Nat × Nat × Nat) × (Nat × Nat × Nat × Nat) :=
  ((x.src, x.dst, x.caseId, x.issue), (y.src, y.dst, y.caseId, y.issue))

theorem projection_loses_state :
    projection a b = projection a otherState ∧
    bound a b ∧ ¬ bound a otherState := by
  simp [projection, bound, linked, a, b, otherState]

theorem no_projection_classifier (f : ((Nat × Nat × Nat × Nat) × (Nat × Nat × Nat × Nat)) → Bool)
    (h₁ : f (projection a b) = true)
    (h₂ : f (projection a otherState) = false) : False := by
  have same := projection_loses_state.1
  rw [same] at h₁
  have bad : true = false := h₁.symm.trans h₂
  cases bad

#print axioms bound_implies_linked
#print axioms bound_same_scope
#print axioms bound_same_state
#print axioms bound_order
#print axioms bound_checked
#print axioms accepted_example
#print axioms linked_not_bound
#print axioms projection_loses_state
#print axioms no_projection_classifier

end Eosphorus.RouteBinding
