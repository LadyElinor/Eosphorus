import Std

set_option autoImplicit false
namespace Eosphorus.IdentityEvidence

inductive Primary where
  | missing | matched | conflict | unchecked
  deriving DecidableEq, BEq

inductive Decision where
  | primary | fallback | unresolved | conflict
  deriving DecidableEq, BEq

/-- Inputs represent externally checked statuses, not authenticated identities. -/
def resolve (p : Primary) (scope aliasOK alternate : Bool) : Decision :=
  if !scope then .unresolved
  else if p = .conflict then .conflict
  else if !aliasOK then .unresolved
  else match p with
    | .matched => .primary
    | .missing => if alternate then .fallback else .unresolved
    | _ => .unresolved

def admitted (d : Decision) : Bool := d == .primary || d == .fallback

theorem scope_required (p : Primary) (a f : Bool) :
    resolve p false a f = .unresolved := rfl

theorem conflict_preserved (a f : Bool) :
    resolve .conflict true a f = .conflict := rfl

theorem unchecked_not_admitted (s a f : Bool) :
    admitted (resolve .unchecked s a f) = false := by
  cases s <;> cases a <;> cases f <;> decide

theorem missing_needs_alternate (s a : Bool) :
    admitted (resolve .missing s a false) = false := by
  cases s <;> cases a <;> decide

theorem missing_fallback :
    resolve .missing true true true = .fallback := rfl

theorem match_independent (f : Bool) :
    resolve .matched true true f = .primary := rfl

theorem alias_required (p : Primary) (s f : Bool) :
    admitted (resolve p s false f) = false := by
  cases p <;> cases s <;> cases f <;> decide

theorem admission_boundary (p : Primary) (s a f : Bool) :
    admitted (resolve p s a f) = true ↔
      s = true ∧ a = true ∧ (p = .matched ∨ (p = .missing ∧ f = true)) := by
  cases p <;> cases s <;> cases a <;> cases f <;> decide

/-- A gate that sees only the identical alternate evidence cannot give
    different outcomes in the missing and conflicting cases. -/
theorem collapsed_status_impossible (g : Bool → Bool → Bool → Decision)
    (missing : g true true true = .fallback)
    (conflict : g true true true = .conflict) : False := by
  have h : Decision.fallback = Decision.conflict := missing.symm.trans conflict
  cases h

#print axioms scope_required
#print axioms conflict_preserved
#print axioms unchecked_not_admitted
#print axioms missing_needs_alternate
#print axioms missing_fallback
#print axioms match_independent
#print axioms alias_required
#print axioms admission_boundary
#print axioms collapsed_status_impossible

end Eosphorus.IdentityEvidence
