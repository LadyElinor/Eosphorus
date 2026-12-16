import Continuity

/-! Book II. Fictional ride, one tick per unit of time. Each example is
checked by the Lean kernel. Examples vary one fact unless stated otherwise. -/
set_option autoImplicit false
namespace Eosphorus.Ride
open Eosphorus.Office Eosphorus.Continuity

-- Office 1 is local. Office 2 is regional. The two lists are nonempty.
def initial : Duty := ⟨⟨1, 10, [41], [73]⟩, 7, 3, 0, 0, 2, 4, [11], false⟩
def trip : Act := task initial 2
def yes : Acceptance := ⟨trip, 1, 0, 4⟩
def permit : Mandate := ⟨trip, 5, 10, none⟩
def team : Staffing := ⟨trip, 5, 10, none⟩
def key : Access := ⟨trip, 11, 4, 5, 20⟩
def ready : Resources := ⟨some ⟨permit, 5⟩, some team, [key]⟩
def offer : Offer := ⟨2, some yes, ready⟩
def acceptedDuty : Duty := transfer initial offer 5
def withdrawn (t : Nat) : Resources :=
  { ready with staff := some { team with lostAt := some t } }
def granted (m : Mandate) : Offer :=
  { offer with resources := { ready with grant := some ⟨m, 5⟩ } }
def lateReceipt : Receipt := ⟨7, 3, 12, 12⟩

-- The earlier helper records acceptance alone. Book II rejects the same
-- assignment when it lacks a current grant.
example : (Office.pass initial.work 2 true).owner = 2 ∧
    transfer initial { offer with resources := { ready with grant := none } } 5 = initial := by
  decide

example : transfer initial offer 4 = initial := by decide
example : acceptedDuty = { initial with
    work := { initial.work with owner := 2 }, serial := 1, since := 5 } := by decide
example : transfer initial { offer with assent := none } 5 = initial := by decide
example : transfer initial { offer with assent := some { yes with recorded := 6 } }
    5 = initial := by decide
example : transfer initial { offer with assent := some { yes with sender := 9 } }
    5 = initial := by decide
example : transfer initial { offer with assent := some { yes with serial := 1 } }
    5 = initial := by decide
example : transfer initial { offer with assent := some { yes with act :=
    { trip with matter := 8 } } } 5 = initial := by decide
example : transfer initial (granted { permit with act := { trip with revision := 2 } })
    5 = initial := by decide
example : transfer initial (granted { permit with act := { trip with officer := 1 } })
    5 = initial := by decide
example : transfer initial (granted { permit with start := 6 }) 5 = initial := by decide
example : transfer initial (granted { permit with last := 6 }) 5 = initial := by decide
example : transfer initial (granted { permit with revokedAt := some 7 })
    5 = initial := by decide
example : qualifies initial (granted { permit with revokedAt := some 8 }) 5 = true := by
  decide
example : transfer initial { offer with resources := { ready with
    grant := some ⟨permit, 6⟩ } } 5 = initial := by decide
example : transfer initial { offer with resources := { ready with staff := none } }
    5 = initial := by decide
def wrongShift : Staffing := { team with act := { trip with revision := 2 } }
example : transfer initial { offer with resources := { ready with staff := some wrongShift } }
    5 = initial := by decide
def futureShift : Staffing := { team with confirmed := 6 }
example : transfer initial { offer with resources := { ready with staff := some futureShift } }
    5 = initial := by decide
example : transfer initial { offer with resources := withdrawn 5 } 5 = initial := by decide
example : transfer initial { offer with resources := withdrawn 7 } 5 = initial := by decide

-- Extend the commissioned hours to isolate the deadline test.
def extra : Offer := { offer with resources :=
  ⟨some ⟨{ permit with last := 20 }, 5⟩, some { team with last := 20 }, [key]⟩ }
example : qualifies initial offer 8 = true := by decide
example : transfer initial extra 9 = initial := by decide
example : transfer initial extra 11 = initial := by decide
example : qualifies { initial with service := 0 } offer 5 = false := by decide

-- A second office accepts the same work back. The first acceptance is stale.
def back : Offer :=
  let a := task initial 1
  ⟨1, some ⟨a, 2, 1, 6⟩, ⟨some ⟨⟨a, 6, 10, none⟩, 6⟩, some ⟨a, 6, 10, none⟩, [{ key with act := a }]⟩⟩
def returned : Duty := transfer acceptedDuty back 6
example : returned.work = initial.work ∧ returned.serial = 2 ∧
    transfer returned offer 7 = returned := by decide

-- Review after a successful handoff. A new report at tick 6 changes the
-- available resources. It cannot rewrite the record available at tick 5.
example : followUp acceptedDuty 5 ready none = .monitor := by decide
example : followUp acceptedDuty 6 ready none = .reviewBackup := by decide
example : followUp acceptedDuty 6 (withdrawn 6) none = .reviewBackup ∧
    acceptedDuty.work.owner = 2 := by decide
example : followUp acceptedDuty 7 (withdrawn 6) none = .escalate := by decide
example : followUp acceptedDuty 7 ready none = .primaryOnly := by decide
example : followUp acceptedDuty 4 ready none = .invalid := by decide
example : delivery acceptedDuty 11 (some lateReceipt) = .unknown := by decide
example : delivery acceptedDuty 12 (some lateReceipt) = .late ∧
    followUp acceptedDuty 12 (withdrawn 6) (some lateReceipt) = .checkLoss ∧
    acceptedDuty.work.losses = [73] := by decide
example : delivery acceptedDuty 12 (some { lateReceipt with arrived := 10 }) = .onTime := by
  decide
example : delivery acceptedDuty 12 (some { lateReceipt with matter := 8 }) = .unknown := by
  decide
example : delivery acceptedDuty 12 (some { lateReceipt with recorded := 9 }) = .unknown := by
  decide

end Eosphorus.Ride

namespace Eosphorus.Ride
open Eosphorus.Continuity

def withAccess (rows : List Access) : Offer :=
  { offer with resources := { ready with access := rows } }

example : transfer initial (withAccess []) 5 = initial := by decide
example : transfer initial (withAccess [{ key with recorded := 6 }]) 5 = initial := by decide
example : transfer initial (withAccess [{ key with key := 12 }]) 5 = initial := by decide
example : transfer initial (withAccess [{ key with act := task initial 1 }]) 5 = initial := by
  decide
example : transfer initial (withAccess [{ key with first := 6 }]) 5 = initial := by decide
example : transfer initial (withAccess [{ key with last := 4 }]) 5 = initial := by decide
example : qualifies initial (withAccess [{ key with last := 5 }]) 5 = true := by decide

-- A key at 5 and a second key at 6. Having both on the list is insufficient.
def twoKeys : Duty := { initial with needs := [11, 12] }
def otherKey : Access := { key with key := 12, first := 6 }
example : qualifies twoKeys (withAccess [{ key with last := 5 }, otherKey]) 5 = false ∧
    qualifies twoKeys (withAccess [{ key with last := 5 }, otherKey]) 6 = false ∧
    qualifies twoKeys (withAccess [key, otherKey]) 6 = true := by decide

-- All possible ticks, including ones outside the two tested above.
example : ∀ t, transfer twoKeys (withAccess [{ key with last := 5 }, otherKey]) t =
    twoKeys := by
  apply disjoint_windows _ _ 11 12 5 (by decide) (by decide)
  · intro w hw _ hk
    simp only [withAccess, List.mem_cons, List.not_mem_nil, or_false] at hw
    rcases hw with rfl | rfl
    · exact Nat.le_refl _
    · simp [otherKey, key] at hk
  · intro w hw _ hk
    simp only [withAccess, List.mem_cons, List.not_mem_nil, or_false] at hw
    rcases hw with rfl | rfl
    · simp [otherKey, key] at hk
    · decide

def regionPhone : PhoneConsent := ⟨trip, 5, 10⟩
def quiet : Duty := transfer (stopCalls initial) offer 5
example : withinPhoneConsent acceptedDuty 6 (some regionPhone) = true ∧
    withinPhoneConsent quiet 6 (some regionPhone) = false ∧
    quiet.work = acceptedDuty.work ∧
    followUp quiet 6 (withdrawn 6) none = .reviewBackup := by decide
example : withinPhoneConsent acceptedDuty 6 none = false := by decide
example : withinPhoneConsent returned 7 (some regionPhone) = false := by decide
example : withinPhoneConsent acceptedDuty 11 (some regionPhone) = false := by decide
example : qualifies { initial with backup := 0 } offer 5 = false := by decide

end Eosphorus.Ride
