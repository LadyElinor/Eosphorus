set_option autoImplicit false
namespace Eosphorus.Dispatch

/-- One fixed act and revision. A material change advances the evidence version. -/
structure State where
  version : Nat
  cleared : Option Nat
  stayed : Bool
  sent : Bool
  deriving DecidableEq

inductive Event where
  | material
  | note
  | stay
  | lift
  | authorize (version : Nat)
  | revoke
  | dispatch
  deriving DecidableEq

def ready (s : State) : Bool :=
  !s.sent && !s.stayed && s.cleared == some s.version

/-- Authorization and stay events are assumed to come from the proper office. -/
def step (s : State) : Event → State
  | .material => {s with version := s.version + 1, cleared := none}
  | .note => s
  | .stay => {s with stayed := true}
  | .lift => {s with stayed := false}
  | .authorize v => if v == s.version then {s with cleared := some v} else s
  | .revoke => {s with cleared := none}
  | .dispatch => if ready s then {s with sent := true} else s

def run (s : State) (xs : List Event) : State := xs.foldl step s

/-- Even a late approval for an older file cannot revive the cleared state. -/
theorem blocked (s : State) (xs : List Event) (k : Nat)
    (current : k ≤ s.version) (empty : s.cleared = none)
    (old : ∀ v, Event.authorize v ∈ xs → v < k) :
    (run s xs).cleared = none ∧ (run s xs).sent = s.sent := by
  induction xs generalizing s with
  | nil => exact ⟨empty, rfl⟩
  | cons e es ih =>
    have facts : k ≤ (step s e).version ∧ (step s e).cleared = none ∧
        (step s e).sent = s.sent := by
      cases e with
      | authorize v =>
        have earlier := old v (by simp)
        have ne : v ≠ s.version := by omega
        simp [step, ne, current, empty]
      | material => exact ⟨Nat.le.step current, rfl, rfl⟩
      | dispatch =>
        have off : ready s = false := by simp [ready, empty]
        simp [step, off, current, empty]
      | _ => simp [step, current, empty]
    have tail := ih (step s e) facts.1 facts.2.1
      (fun v h => old v (List.mem_cons_of_mem _ h))
    exact ⟨tail.1, tail.2.trans facts.2.2⟩

theorem after_change (s : State) (xs : List Event)
    (old : ∀ v, Event.authorize v ∈ xs → v ≤ s.version) :
    (run s (.material :: xs)).sent = s.sent := by
  exact (blocked (step s .material) xs (s.version + 1) (Nat.le_refl _) rfl
    (fun v h => Nat.lt_succ_of_le (old v h))).2

theorem stay_survives_review (s : State) (v : Nat) :
    ready (step (step s .stay) (.authorize v)) = false := by
  simp [step]
  split <;> simp [ready]

theorem sent_persists (s : State) (xs : List Event) (h : s.sent = true) :
    (run s xs).sent = true := by
  induction xs generalizing s with
  | nil => exact h
  | cons e es ih =>
    apply ih (step s e)
    cases e <;> simp [step, ready, h]
    split <;> simp [h]

end Eosphorus.Dispatch
#print axioms Eosphorus.Dispatch.blocked
#print axioms Eosphorus.Dispatch.after_change
#print axioms Eosphorus.Dispatch.stay_survives_review
#print axioms Eosphorus.Dispatch.sent_persists
