import Std
set_option autoImplicit false

namespace Eosphorus.RelationalCare

/-- One beneficiary, one period, comparable units; funded capacity and paid
delivery are distinct fields. Future delivery and the legitimacy of the
floor are separate questions. -/
structure Provision where
  owed : Nat
  funded : Nat
  paidDelivered : Nat
  giftReceived : Nat

def observed (p : Provision) : Nat := p.paidDelivered + p.giftReceived
def protectedFloor (p : Provision) : Prop := p.owed ≤ p.funded

/-- Protection against any gift renewal, including zero. -/
theorem protected_iff_all_renewals (p : Provision) :
    protectedFloor p ↔ ∀ gift : Nat, p.owed ≤ p.funded + gift := by
  constructor
  · intro h gift
    unfold protectedFloor at h
    omega
  · intro h
    simpa [protectedFloor] using h 0

theorem equal_delivery_different_floor :
    let a : Provision := ⟨2, 2, 1, 1⟩
    let b : Provision := ⟨2, 1, 1, 1⟩
    a.paidDelivered = b.paidDelivered ∧ a.giftReceived = b.giftReceived ∧
    observed a = observed b ∧ protectedFloor a ∧ ¬ protectedFloor b := by
  simp [observed, protectedFloor]

/-- Supplied status for a distinct participant on a particular occasion.
No psychological claim is inferred from these flags. -/
structure Participant where
  accepts : Bool
  safeDecline : Bool
  present : Bool

structure Invitation where
  accessible : Bool
  first : Participant
  second : Participant

def count (s : Invitation) : Nat :=
  (if s.first.present then 1 else 0) + (if s.second.present then 1 else 0)
def jointOpportunity (s : Invitation) : Bool :=
  s.accessible && s.first.accepts && s.second.accepts &&
    s.first.safeDecline && s.second.safeDecline

theorem equal_attendance_different_opportunity :
    let yes : Participant := ⟨true, true, true⟩
    let constrained : Participant := ⟨true, false, true⟩
    let a : Invitation := ⟨true, yes, yes⟩
    let b : Invitation := ⟨true, yes, constrained⟩
    count a = count b ∧ jointOpportunity a = true ∧ jointOpportunity b = false := by
  simp [count, jointOpportunity]

theorem opportunity_without_attendance :
    let invited : Participant := ⟨true, true, false⟩
    let s : Invitation := ⟨true, invited, invited⟩
    jointOpportunity s = true ∧ count s = 0 := by
  simp [count, jointOpportunity]

end Eosphorus.RelationalCare
#print axioms Eosphorus.RelationalCare.protected_iff_all_renewals
#print axioms Eosphorus.RelationalCare.equal_delivery_different_floor
#print axioms Eosphorus.RelationalCare.equal_attendance_different_opportunity
#print axioms Eosphorus.RelationalCare.opportunity_without_attendance
