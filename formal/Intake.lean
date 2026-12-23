import Dispatch
import Eosphorus

set_option autoImplicit false
namespace Eosphorus.Intake

/-- Can the retained record answer this question for every possible history? -/
def Recoverable {H R : Type} (record : H → R) (question : H → Prop) : Prop :=
  ∃ answer : R → Prop, ∀ h, answer (record h) ↔ question h

theorem criterion {H R : Type} (record : H → R) (question : H → Prop) :
    Recoverable record question ↔
      ∀ h k, record h = record k → (question h ↔ question k) := by
  constructor
  · rintro ⟨answer, correct⟩ h k same
    rw [← correct h, ← correct k, same]
  · intro consistent
    refine ⟨fun r => ∃ k, record k = r ∧ question k, ?_⟩
    intro h
    constructor
    · rintro ⟨k, eq, yes⟩
      exact (consistent k h eq).mp yes
    · exact fun yes => ⟨h, rfl, yes⟩

/-- Hold other actions fixed. Each item is an attempted challenge.
A true item disputes the particular attribution under review. -/
def admitted (capacity : Nat) (xs : List Bool) := xs.take capacity

def disputed (xs : List Bool) : Prop := true ∈ xs

theorem finite_limit (n : Nat) {R : Type} (report : List Bool → R) :
    ¬ Recoverable (fun xs => report (admitted n xs)) disputed := by
  intro recover
  let quiet := List.replicate n false
  have same : admitted n (quiet ++ [true]) = admitted n quiet := by
    have len : quiet.length = n := by simp [quiet]
    unfold admitted
    have take : (quiet ++ [true]).take n = quiet := by
      rw [← len, List.take_left]
    rw [take, List.take_of_length_le (Nat.le_of_eq len)]
  have bad := (criterion _ _ |>.mp recover (quiet ++ [true]) quiet
    (congrArg report same)).mp (by simp [disputed])
  simp [disputed, quiet] at bad

/-- A receipt flag must be set before truncation, including at zero capacity. -/
def receipt (n : Nat) (xs : List Bool) := (admitted n xs, xs.contains true)

theorem receipt_suffices (n : Nat) : Recoverable (receipt n) disputed := by
  refine ⟨fun r => r.2 = true, ?_⟩
  intro xs
  simp [receipt, disputed]

open Eosphorus.Dispatch

/-- The dispatcher actually receives the hold as a material change. -/
theorem delivered_hold (s : State) (n : Nat) (xs : List Bool)
    (notice : disputed xs) (later : List Event)
    (old : ∀ v, Event.authorize v ∈ later → v ≤ s.version) :
    (run s (if (receipt n xs).2 then .material :: later else later)).sent = s.sent := by
  have yes : (receipt n xs).2 = true := by simpa [receipt, disputed] using notice
  rw [if_pos yes]
  exact after_change s later old

end Eosphorus.Intake
#print axioms Eosphorus.Intake.criterion
#print axioms Eosphorus.Intake.finite_limit
#print axioms Eosphorus.Intake.receipt_suffices
#print axioms Eosphorus.Intake.delivered_hold

namespace Eosphorus.Intake
open Eosphorus.Dispatch Eosphorus.Relations

/-- The caller binds the ledger and the single-claim dispatch history. -/
def UnopposedAfterOpportunity (l : Ledger) (c : Claim) (s : State) : Prop :=
  Unopposed l c ∧ ∃ o, s.opportunity = some o ∧ completed o s.version s.minimum s.now = true

theorem unopposed_send (l : Ledger) (c : Claim) (s : State)
    (quiet : Unopposed l c) (before : s.sent = false)
    (sent : (step s .dispatch).sent = true) : UnopposedAfterOpportunity l c s :=
  ⟨quiet, dispatch_requires_opportunity s before sent⟩

theorem quiet_without_notice (s : State) (absent : s.opportunity = none)
    (l : Ledger) (c : Claim) : ¬ UnopposedAfterOpportunity l c s := by
  simp [UnopposedAfterOpportunity, absent]
end Eosphorus.Intake
