import Std
namespace Eosphorus.SettlementReporting

/-- One event in isolation. Job state and the reporting counter are distinct. -/
structure Projection where
  recorded : Bool
  count : Nat
  deriving DecidableEq

def unchecked (p : Projection) : Projection := ⟨true, p.count + 1⟩
def once (p : Projection) : Projection :=
  if p.recorded then p else ⟨true, p.count + 1⟩

theorem duplicate_keeps_job_state (p : Projection) :
    (unchecked (unchecked p)).recorded = (unchecked p).recorded := rfl

theorem duplicate_inflates_report (p : Projection) :
    (unchecked (unchecked p)).count = (unchecked p).count + 1 := rfl

theorem checked_replay_idempotent (p : Projection) :
    once (once p) = once p := by
  cases p with
  | mk recorded count => cases recorded <;> rfl

/-- A toy model of the two source guards, with time abstracted to expiry. -/
structure Job where
  accepted : Bool
  completed : Bool
  settled : Bool
  expired : Bool
  deriving DecidableEq

def canComplete (j : Job) : Bool := j.accepted && !j.completed && !j.settled
def canRefund (j : Job) : Bool := j.expired && !j.completed && !j.settled

def late : Job := ⟨true, false, false, true⟩

theorem expiry_does_not_select_one_next_act :
    canComplete late = true ∧ canRefund late = true := by decide

def markComplete (j : Job) : Job := {j with completed := true}
def refund (j : Job) : Job := {j with settled := true}

theorem completion_closes_refund (j : Job) :
    canRefund (markComplete j) = false := by simp [canRefund, markComplete]

theorem refund_closes_completion (j : Job) :
    canComplete (refund j) = false := by simp [canComplete, refund]

#print axioms duplicate_keeps_job_state
#print axioms duplicate_inflates_report
#print axioms checked_replay_idempotent
#print axioms expiry_does_not_select_one_next_act
#print axioms completion_closes_refund
#print axioms refund_closes_completion
end Eosphorus.SettlementReporting
