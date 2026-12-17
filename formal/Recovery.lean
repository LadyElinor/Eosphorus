import Eosphorus

/-! AD-001. A durable record and a live permission answer different questions.
The archive, grant generation and clock are supplied. A restart is modeled only
as reopening the same store. It proves nothing about storage or key integrity. -/
set_option autoImplicit false
namespace Eosphorus.Recovery

structure Archive where
  observation : Nat
  objection : Nat
  receipt : Nat
  deriving DecidableEq

structure Grant where
  action : Nat
  generation : Nat
  issued : Nat
  expiresBefore : Nat
  deriving DecidableEq

structure Store where
  archive : Archive
  generation : Nat
  deriving DecidableEq

/-- Reopening the same durable state does not change its contents. -/
def restart (s : Store) : Store := s

/-- Revocation advances the authority generation. It does not erase history. -/
def revoke (s : Store) : Store := {s with generation := s.generation + 1}

def live (s : Store) (now : Nat) (g : Grant) : Bool :=
  decide (g.generation = s.generation ∧ g.issued ≤ now ∧ now < g.expiresBefore)

/-- A policy audience receives the record only through its current grant. -/
def policyRecord (s : Store) (now : Nat) (g : Grant) : Option Archive :=
  if live s now g then some s.archive else none

/-- This represents a separately trusted custodian, not a policy permission. -/
def operatorRecord (s : Store) : Archive := s.archive

theorem restart_preserves_archive (s : Store) :
    operatorRecord (restart s) = operatorRecord s := rfl

theorem restart_preserves_generation (s : Store) :
    (restart s).generation = s.generation := rfl

theorem revocation_preserves_archive (s : Store) :
    operatorRecord (revoke s) = operatorRecord s := rfl

theorem old_grant_dies (s : Store) (now : Nat) (g : Grant)
    (old : g.generation = s.generation) : live (revoke s) now g = false := by
  simp [live, revoke, old]

theorem restart_does_not_revive (s : Store) (now : Nat) (g : Grant)
    (old : g.generation = s.generation) :
    policyRecord (restart (revoke s)) now g = none := by
  simp [policyRecord, restart, old_grant_dies s now g old]

theorem fresh_generation (s : Store) (now : Nat) (g : Grant)
    (current : live (revoke s) now g = true) :
    g.generation = s.generation + 1 := by
  simp only [live, decide_eq_true_eq] at current
  exact current.1

/-- The same record can remain recoverable to a custodian while an old audience
loses access. Record identity alone therefore cannot certify live authority. -/
theorem custody_is_not_permission (s : Store) (now : Nat) (g : Grant)
    (old : g.generation = s.generation) :
    operatorRecord (restart (revoke s)) = operatorRecord s ∧
      policyRecord (restart (revoke s)) now g = none := by
  exact ⟨rfl, restart_does_not_revive s now g old⟩

end Eosphorus.Recovery

#print axioms Eosphorus.Recovery.restart_preserves_archive
#print axioms Eosphorus.Recovery.restart_preserves_generation
#print axioms Eosphorus.Recovery.revocation_preserves_archive
#print axioms Eosphorus.Recovery.old_grant_dies
#print axioms Eosphorus.Recovery.restart_does_not_revive
#print axioms Eosphorus.Recovery.fresh_generation
#print axioms Eosphorus.Recovery.custody_is_not_permission
