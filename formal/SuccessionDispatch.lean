import AccountableSuccession
import Succession
import Ride

/-! Bridge to the existing Book II service rehearsal. Operation/realm IDs,
verified manifest content, policy identity and current generation come from
the independent ledger. The old register supplies the exact matter, revision,
tenure, office, objections and service prerequisites. -/
set_option autoImplicit false
namespace Eosphorus.SuccessionDispatch
open Eosphorus.Continuity Eosphorus.Succession

def aligned (s : AccountableSuccession.State) (r : Register) : Bool :=
  decide (s.scope.matter = r.duty.matter ∧ s.intent = r.duty.revision ∧
    s.owner = r.duty.work.owner ∧ s.tenure = r.duty.serial ∧
    s.due = r.duty.work.due ∧ s.objections.map AccountableSuccession.Objection.id = r.duty.work.objections ∧
    r.duty.since ≤ s.tick)

def move (s : AccountableSuccession.State) (r : Register) (a : AccountableSuccession.Acceptance)
    (o : Offer) (now : Nat) : AccountableSuccession.State × Register :=
  if aligned s r && AccountableSuccession.handoffOK s a now &&
      (a.successor == o.successor) && qualifies r.duty o now then
    (AccountableSuccession.handoff s a now, Succession.step r (o,now))
  else (s,r)

theorem move_requires_both (s : AccountableSuccession.State) (r : Register)
    (a : AccountableSuccession.Acceptance) (o : Offer) (now : Nat)
    (h : move s r a o now ≠ (s,r)) :
    AccountableSuccession.handoffOK s a now = true ∧ qualifies r.duty o now = true := by
  unfold move at h
  split at h
  · rename_i accepted
    simp only [Bool.and_eq_true, beq_iff_eq] at accepted
    exact ⟨accepted.1.1.2, accepted.2⟩
  · contradiction

theorem move_preserves_alignment (s : AccountableSuccession.State) (r : Register)
    (a : AccountableSuccession.Acceptance) (o : Offer) (now : Nat)
    (h : aligned s r = true) :
    aligned (move s r a o now).1 (move s r a o now).2 = true := by
  unfold move
  split
  · rename_i accepted
    simp only [Bool.and_eq_true, beq_iff_eq] at accepted
    obtain ⟨⟨⟨_, ah⟩, same⟩, q⟩ := accepted
    simp only [aligned, decide_eq_true_eq] at h
    simp [AccountableSuccession.handoff, ah, Succession.step, transfer, q, aligned,
      Eosphorus.Office.pass, same, h]
  · exact h

def service (s : AccountableSuccession.State) (r : Register)
    (g : AccountableSuccession.Grant) (view now : Nat) (resources : Resources)
    (obs : Observation) (approval : Approval) (absence : Option Observation) (cover : Option Cover)
    (finalGate : Bool) : AccountableSuccession.State :=
  AccountableSuccession.dispatch s g view now
    (aligned s r && readyNow r now resources obs approval absence cover && finalGate)

theorem no_service_without_existing_readiness (s : AccountableSuccession.State) (r : Register)
    (g : AccountableSuccession.Grant) (view now : Nat) (resources : Resources)
    (obs : Observation) (approval : Approval) (absence : Option Observation) (cover : Option Cover)
    (gate : Bool) (h : readyNow r now resources obs approval absence cover = false) :
    service s r g view now resources obs approval absence cover gate = s := by
  simp [service, h, AccountableSuccession.dispatch, AccountableSuccession.dispatchOK]

theorem no_service_without_final_gate (s : AccountableSuccession.State) (r : Register)
    (g : AccountableSuccession.Grant) (view now : Nat) (resources : Resources)
    (obs : Observation) (approval : Approval) (absence : Option Observation) (cover : Option Cover) :
    service s r g view now resources obs approval absence cover false = s := by
  simp [service, AccountableSuccession.dispatch, AccountableSuccession.dispatchOK]

-- Use the actual fictional Thursday ride and resources.
open Eosphorus.Ride
private def original : Register := ⟨initial, 6⟩
private def ledger : AccountableSuccession.State :=
  ⟨⟨1,7,1⟩,3,73,1,0,7,20,10,[⟨41,1,0⟩],.reserved,0⟩
private def acceptance : AccountableSuccession.Acceptance :=
  ⟨ledger.scope,1,0,2,ledger.objections,3,73,10,true⟩
private def next := move ledger original acceptance offer 5
private def obs : Observation := ⟨trip,1,52,5⟩
private def app : Approval := ⟨obs,5,8⟩
private def grant : AccountableSuccession.Grant := ⟨ledger.scope,3,2,1,7,20,5,8⟩
example : next.1.owner = 2 ∧ next.2.duty.work.owner = 2 ∧ aligned next.1 next.2 = true := by decide
example : move ledger original {acceptance with objections := []} offer 5 = (ledger,original) := by decide
example : move ledger original acceptance offer 4 = (ledger,original) := by decide
example : (service next.1 next.2 grant 7 6 ready obs app none none true).phase = .unknown := by decide
example : service next.1 next.2 grant 6 6 ready obs app none none true = next.1 := by decide
example : service next.1 next.2 grant 7 6 (withdrawn 6) obs app none none true = next.1 := by decide

#print axioms move_requires_both
#print axioms move_preserves_alignment
#print axioms no_service_without_existing_readiness
#print axioms no_service_without_final_gate
end Eosphorus.SuccessionDispatch
