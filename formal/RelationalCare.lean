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

/-- One person and a specified opportunity; grounds are supplied, not
inferred from dignity, past attendance, or office. A route is independently
checked for practical access. -/
structure RoleAccess where
  independentGround : Bool
  roleGround : Bool
  reachable : Bool

def admitted (s : RoleAccess) (active : Bool) : Bool :=
  s.independentGround || (s.roleGround && active)

def reachableOpportunity (s : RoleAccess) (active : Bool) : Bool :=
  admitted s active && s.reachable

theorem after_role_access_iff (s : RoleAccess) :
    reachableOpportunity s false = true ↔
      s.independentGround = true ∧ s.reachable = true := by
  simp [reachableOpportunity, admitted]

theorem independent_ground_invariant (s : RoleAccess)
    (h : s.independentGround = true) :
    reachableOpportunity s true = reachableOpportunity s false := by
  simp [reachableOpportunity, admitted, h]

/-- Both active holders have access. Ending the role distinguishes grounds. -/
theorem role_loss_countermodel :
    let a : RoleAccess := ⟨true, true, true⟩
    let b : RoleAccess := ⟨false, true, true⟩
    reachableOpportunity a true = reachableOpportunity b true ∧
    reachableOpportunity a true = true ∧
    reachableOpportunity a false = true ∧
    reachableOpportunity b false = false := by
  decide

/-- Keeping eligibility does not establish that the route still exists. -/
theorem admitted_without_route :
    let s : RoleAccess := ⟨true, false, false⟩
    admitted s false = true ∧ reachableOpportunity s false = false := by
  decide

end Eosphorus.RelationalCare
#print axioms Eosphorus.RelationalCare.protected_iff_all_renewals
#print axioms Eosphorus.RelationalCare.equal_delivery_different_floor
#print axioms Eosphorus.RelationalCare.equal_attendance_different_opportunity
#print axioms Eosphorus.RelationalCare.opportunity_without_attendance

#print axioms Eosphorus.RelationalCare.after_role_access_iff
#print axioms Eosphorus.RelationalCare.independent_ground_invariant
#print axioms Eosphorus.RelationalCare.role_loss_countermodel
#print axioms Eosphorus.RelationalCare.admitted_without_route
