import Continuity
import FrontierWarrant

set_option autoImplicit false
namespace Eosphorus.CascadeTransfer
open Eosphorus.Continuity

/-- A valid handoff precedes loss of the execution grant. At a later check
with no remaining backup window, the successor still owns the open work.
The review veto and the loss of the actual grant are separate premises. -/
theorem successor_escalates (d : Duty) (o : Offer) (t now : Nat)
    (r : Resources) (record : Option Receipt)
    (review : FrontierWarrant.Review) (liveState : FrontierWarrant.Live)
    (withdrawn : ¬ review.currentAuthority) (noGrant : r.grant = none)
    (acceptedOffer : qualifies d o t = true) (later : t ≤ now)
    (reserve : 0 < d.backup) (missed : d.work.due < now + d.backup)
    (outstanding : delivery d now record = .unknown) :
    ¬ FrontierWarrant.Eligible review liveState ∧
    (transfer d o t).work.owner = o.successor ∧
    (transfer d o t).work.due = d.work.due ∧
    delivery (transfer d o t) now record = .unknown ∧
    followUp (transfer d o t) now r record = .escalate := by
  have unpaid := (transfer_cannot_change_delivery d o t now record).trans outstanding
  refine ⟨?_, ?_, ?_, unpaid, ?_⟩
  · simp [FrontierWarrant.Eligible, withdrawn]
  · simp [transfer, acceptedOffer, Eosphorus.Office.pass]
  · simp [transfer, acceptedOffer, Eosphorus.Office.pass]
  · refine lost_backup_escalates (transfer d o t) now r record ?_ ?_ unpaid ?_ ?_
    all_goals simp [transfer, acceptedOffer, Eosphorus.Office.pass, later, reserve, missed,
      viable, authorized, noGrant]

#print axioms successor_escalates
end Eosphorus.CascadeTransfer
