import Succession
import Ride
set_option autoImplicit false
namespace Eosphorus.SuccessionCases
open Eosphorus.Succession Eosphorus.Ride Eosphorus.Continuity

private def start : Register := ⟨stopCalls initial,6⟩
private def regional := replay start [(offer,5)]
private def again := replay regional [(back,6)]
private def original : Observation := ⟨task initial 1,0,51,4⟩
private def observed : Observation := ⟨trip,1,52,5⟩
private def missing : Observation := ⟨trip,1,53,6⟩
private def approval : Approval := ⟨observed,5,8⟩
private def standby : Cover := ⟨3,trip,1,4,9,6⟩
private def coverAt (t : Nat) (c : Cover) := route regional t (some missing) (some c)

example : replay start [] = start := by decide
example : replay start [(offer,4)] = start := by decide
example : regional.duty = quiet ∧ regional.reviewAt = 6 := by decide
example : replay regional [(offer,6)] = regional := by decide
example : again.duty.work.owner = 1 ∧ again.duty.serial = 2 ∧ again.duty.callsStopped = true := by decide
example : serviceEvidence regional 6 ready observed approval = true := by decide
example : serviceEvidence regional 6 ready original ⟨original,4,9⟩ = false := by decide
example : serviceEvidence regional 6 ready observed ⟨original,4,9⟩ = false := by decide
example : serviceEvidence regional 6 ready {observed with record := 54} approval = false := by decide
example : serviceEvidence regional 8 ready observed approval = false := by decide
example : serviceEvidence regional 6 (withdrawn 6) observed approval = false := by decide
example : serviceEvidence again 6 back.resources original ⟨original,4,9⟩ = false := by decide
example : route regional 6 (some missing) none = .uncovered := by decide
example : coverAt 5 standby = .ordinary 2 := by decide
example : coverAt 6 standby = .coordinate 3 := by decide
example : coverAt 6 {standby with accepted := 7} = .uncovered := by decide
example : coverAt 9 standby = .uncovered := by decide
example : coverAt 6 {standby with tenure := 0} = .uncovered := by decide
example : route again 7 (some missing) (some standby) = .ordinary 1 := by decide
example : followUp regional.duty 6 ready none = .reviewBackup := by decide
example : followUp regional.duty 7 (withdrawn 6) none = .escalate := by decide
example : readyNow regional 6 ready observed approval none none = true := by decide
example : readyNow regional 6 ready observed approval (some missing) none = false := by decide
example : readyNow regional 6 ready observed approval (some missing) (some standby) = false := by decide
example : coverAt 7 {standby with designated := 7, accepted := 7} = .uncovered := by decide
end Eosphorus.SuccessionCases
