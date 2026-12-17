import Eosphorus

/-! AD-002. A refusal, an open duty and authority to perform a particular act
are separate inputs. The model does not decide where a duty or mandate comes
from, whether either is legitimate, or whether an act succeeded. -/
set_option autoImplicit false
namespace Eosphorus.AfterRefusal

inductive Act where
  | contact
  | inspectOwnRecords
  | settle
  | publish
  deriving DecidableEq

structure State where
  dutyOpen : Bool
  contactAllowed : Bool
  inquiryMandate : Bool
  settlementMandate : Bool
  deriving DecidableEq

/-- Refusal changes the permission to contact. It does not silently rewrite the
separately supplied duty or the office's other mandates. -/
def refuse (s : State) : State := {s with contactAllowed := false}

def allowed (s : State) : Act → Bool
  | .contact => s.contactAllowed
  | .inspectOwnRecords => s.inquiryMandate
  | .settle => s.dutyOpen && s.settlementMandate
  | .publish => false

theorem refusal_stops_contact (s : State) :
    allowed (refuse s) .contact = false := rfl

theorem refusal_preserves_duty (s : State) :
    (refuse s).dutyOpen = s.dutyOpen := rfl

theorem refusal_preserves_inquiry_mandate (s : State) :
    (refuse s).inquiryMandate = s.inquiryMandate := rfl

theorem independent_inquiry_may_continue (s : State)
    (live : s.inquiryMandate = true) :
    allowed (refuse s) .inspectOwnRecords = true := by
  simpa [allowed, refuse] using live

/-- An admitted debt is not itself authority to execute a settlement. -/
theorem duty_is_not_settlement_authority (s : State)
    (owed : s.dutyOpen = true) (noMandate : s.settlementMandate = false) :
    allowed (refuse s) .settle = false := by
  simp [allowed, refuse, owed, noMandate]

/-- Contact status alone cannot reveal whether an independently grounded duty
remains. One refused matter may be open while another was conditional, expired
or already closed. -/
theorem refusal_cannot_decide_duty :
    ¬ ∃ judge : Bool → Bool, ∀ s : State,
      judge (refuse s).contactAllowed = (refuse s).dutyOpen := by
  rintro ⟨judge, correct⟩
  let openMatter : State := ⟨true, true, false, false⟩
  let closedMatter : State := ⟨false, true, false, false⟩
  have openEq : judge false = true := by
    simpa [openMatter, refuse] using correct openMatter
  have closedEq : judge false = false := by
    simpa [closedMatter, refuse] using correct closedMatter
  have impossible : true = false := openEq.symm.trans closedEq
  cases impossible

end Eosphorus.AfterRefusal

#print axioms Eosphorus.AfterRefusal.refusal_stops_contact
#print axioms Eosphorus.AfterRefusal.refusal_preserves_duty
#print axioms Eosphorus.AfterRefusal.refusal_preserves_inquiry_mandate
#print axioms Eosphorus.AfterRefusal.independent_inquiry_may_continue
#print axioms Eosphorus.AfterRefusal.duty_is_not_settlement_authority
#print axioms Eosphorus.AfterRefusal.refusal_cannot_decide_duty
