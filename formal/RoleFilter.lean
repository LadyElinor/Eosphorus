namespace Eosphorus.RoleFilter

inductive Category where
  | staff | partner | unclassified
  deriving DecidableEq, Repr

/-- Boolean inputs represent role records in two distinct source scopes,
    not authentication, current appointment or conduct. -/
structure Evidence where
  releaseStaff : Bool
  supplementStaff : Bool
  releasePartner : Bool
  supplementPartner : Bool

def display (e : Evidence) : Category :=
  if e.releasePartner || e.supplementPartner then .partner
  else if e.releaseStaff || e.supplementStaff then .staff
  else .unclassified

def staffInRelease (e : Evidence) : Bool := e.releaseStaff

theorem staff_display_not_release_record :
    display ⟨false, true, false, false⟩ = .staff ∧
      staffInRelease ⟨false, true, false, false⟩ = false := by decide

theorem partner_display_not_staff_exclusion :
    display ⟨true, false, false, true⟩ = .partner ∧
      staffInRelease ⟨true, false, false, true⟩ = true := by decide

theorem same_display_different_scope :
    display ⟨true, false, false, false⟩ = display ⟨false, true, false, false⟩ ∧
      staffInRelease ⟨true, false, false, false⟩ ≠
        staffInRelease ⟨false, true, false, false⟩ := by decide

theorem no_display_only_query (q : Category → Bool)
    (correct : ∀ e, q (display e) = staffInRelease e) : False := by
  have h₁ : q .staff = true := correct ⟨true, false, false, false⟩
  have h₂ : q .staff = false := correct ⟨false, true, false, false⟩
  have h : true = false := h₁.symm.trans h₂
  cases h

theorem supplement_does_not_change_release_query (a b c d x y : Bool) :
    staffInRelease ⟨a, b, c, d⟩ = staffInRelease ⟨a, x, c, y⟩ := rfl

theorem release_record_survives_priority (b c d : Bool) :
    staffInRelease ⟨true, b, c, d⟩ = true := rfl

#print axioms staff_display_not_release_record
#print axioms partner_display_not_staff_exclusion
#print axioms same_display_different_scope
#print axioms no_display_only_query
#print axioms supplement_does_not_change_release_query
#print axioms release_record_survives_priority

end Eosphorus.RoleFilter
