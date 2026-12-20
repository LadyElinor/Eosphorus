import Std

namespace Eosphorus.CorrectionStability

/-- This is stability only on the supplied finite scenario list. -/
def StableOn {α : Type} (scope : List Nat) (baseline : α) (replay : Nat → α) : Prop :=
  ∀ i ∈ scope, replay i = baseline

def CheckedStable {α : Type} (required checked : List Nat)
    (baseline : α) (replay : Nat → α) : Prop :=
  required ≠ [] ∧ (∀ i ∈ required, i ∈ checked) ∧ StableOn required baseline replay

theorem missing_blocks {α : Type} (required checked : List Nat)
    (baseline : α) (replay : Nat → α) (i : Nat)
    (needed : i ∈ required) (missing : i ∉ checked) :
    ¬ CheckedStable required checked baseline replay := by
  intro h
  exact missing (h.2.1 i needed)

theorem changed_blocks {α : Type} (required checked : List Nat)
    (baseline : α) (replay : Nat → α) (i : Nat)
    (needed : i ∈ required) (changed : replay i ≠ baseline) :
    ¬ CheckedStable required checked baseline replay := by
  intro h
  exact changed (h.2.2 i needed)

theorem empty_blocks {α : Type} (checked : List Nat) (baseline : α) (replay : Nat → α) :
    ¬ CheckedStable [] checked baseline replay := by
  intro h
  exact h.1 rfl

theorem project_checked_stable {α β : Type} (required checked : List Nat)
    (baseline : α) (replay : Nat → α) (project : α → β)
    (h : CheckedStable required checked baseline replay) :
    CheckedStable required checked (project baseline) (fun i => project (replay i)) := by
  exact ⟨h.1, h.2.1, fun i hi => congrArg project (h.2.2 i hi)⟩

/-- An unchanged disposition need not imply an unchanged amount. -/
theorem projection_not_full :
    ((true, 100) : Bool × Nat).1 = ((true, 70) : Bool × Nat).1 ∧
      ((true, 100) : Bool × Nat) ≠ ((true, 70) : Bool × Nat) := by
  decide

/-- Independent sufficient grounds in a stipulated rule. Individual loss of
    either ground does not imply stability under their joint loss. -/
def granted (groundA groundB : Bool) : Bool := groundA || groundB

theorem individual_not_joint :
    granted false true = granted true true ∧
    granted true false = granted true true ∧
    granted false false ≠ granted true true := by
  decide

#print axioms missing_blocks
#print axioms changed_blocks
#print axioms empty_blocks
#print axioms project_checked_stable
#print axioms projection_not_full
#print axioms individual_not_joint

end Eosphorus.CorrectionStability
