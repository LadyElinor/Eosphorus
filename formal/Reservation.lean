import Selection

set_option autoImplicit false
namespace Eosphorus.Reservation
open Eosphorus.Care Eosphorus.Selection

/-- One outstanding remainder of one award revision, shared across destinations. -/
structure Slot where
  target : Award
  amount : Nat
  deriving DecidableEq

def slot (i : Instruction) : Slot := ⟨i.target, i.amount⟩

/-- A separate authority has checked this exact choice and its commission.
The expiry and recorded revocation are rechecked at reservation. -/
structure Approval where
  choice : Choice
  issued : Nat
  last : Nat
  revokedAt : Option Nat

structure Request where
  dossier : Case
  routes : File
  choice : Choice
  now : Nat
  approval : Option Approval

def eligible (k : Slot) (r : Request) : Bool :=
  match r.approval with
  | none => false
  | some g =>
    decide (slot r.choice.chosen = k ∧ 0 < k.amount ∧ g.choice = r.choice ∧
      r.choice.tick ≤ g.issued ∧ g.issued ≤ r.now ∧ r.now ≤ g.last) &&
    !(g.revokedAt.any fun t => decide (t ≤ r.now)) &&
    stands r.dossier r.routes r.choice r.now

/-- The result records newly accepted instructions. It never denotes a credit. -/
def accept (k : Slot) (held : Option Instruction) (r : Request) : Option Instruction :=
  if held.isNone && eligible k r then some r.choice.chosen else none

def batch (k : Slot) (held : Option Instruction) : List Request → List Instruction
  | [] => []
  | r :: rs =>
    match accept k held r with
    | none => batch k held rs
    | some i => i :: batch k (some i) rs

theorem no_approval (k : Slot) (held : Option Instruction) (r : Request) :
    accept k held {r with approval := none} = none := by simp [accept, eligible]

theorem accepted_has_current_basis (k : Slot) (held : Option Instruction) (r : Request)
    (i : Instruction) (h : accept k held r = some i) :
    i = r.choice.chosen ∧ slot i = k ∧ stands r.dossier r.routes r.choice r.now = true := by
  unfold accept at h
  split at h
  · rename_i good
    have eq := Option.some.inj h
    subst i
    cases hg : r.approval with
    | none => simp [eligible, hg] at good
    | some g =>
      simp only [eligible, hg, Bool.and_eq_true, decide_eq_true_eq] at good
      exact ⟨rfl, good.2.1.1.1, good.2.2⟩
  · contradiction

theorem held_blocks_batch (k : Slot) (i : Instruction) (rs : List Request) :
    batch k (some i) rs = [] := by
  induction rs with
  | nil => rfl
  | cons r rs ih => simp [batch, accept, ih]

theorem at_most_one (k : Slot) (rs : List Request) :
    (batch k none rs).length ≤ 1 := by
  induction rs with
  | nil => exact Nat.zero_le _
  | cons r rs ih =>
    cases h : accept k none r with
    | none => simpa [batch, h] using ih
    | some i => simp [batch, h, held_blocks_batch]

end Eosphorus.Reservation
#print axioms Eosphorus.Reservation.no_approval
#print axioms Eosphorus.Reservation.accepted_has_current_basis
#print axioms Eosphorus.Reservation.held_blocks_batch
#print axioms Eosphorus.Reservation.at_most_one
