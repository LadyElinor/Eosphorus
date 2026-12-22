namespace Eosphorus.ReportingAppointment

/-- Explicit stated service interval, half-open. -/
structure Window where
  district : Nat
  start : Nat
  finish : Nat
  nonempty : start < finish

structure Observation where
  reportingDistrict : Nat
  publicationDay : Nat
  appointment : Option Window

def reportView (r : Observation) : Nat × Nat :=
  (r.reportingDistrict, r.publicationDay)

/-- Covers the query as a supplied statement, not as verified reality. -/
def covers (r : Observation) (district day : Nat) : Bool :=
  match r.appointment with
  | none => false
  | some w => decide (w.district = district ∧ w.start ≤ day ∧ day < w.finish)

def sample (district : Nat) : Observation :=
  ⟨1, 20, some ⟨district, 10, 15, by decide⟩⟩

theorem equal_report_different_binding :
    reportView (sample 1) = reportView (sample 2) ∧
      covers (sample 1) 1 12 ≠ covers (sample 2) 1 12 := by decide

theorem no_report_only_query (q : Nat × Nat → Nat → Nat → Bool)
    (correct : ∀ r d t, q (reportView r) d t = covers r d t) : False := by
  have h₁ : q (1, 20) 1 12 = true := correct (sample 1) 1 12
  have h₂ : q (1, 20) 1 12 = false := correct (sample 2) 1 12
  have h : true = false := h₁.symm.trans h₂
  cases h

theorem publication_not_service_day : covers (sample 1) 1 20 = false := by decide

theorem missing_binding_does_not_cover (d p q t : Nat) :
    covers ⟨d, p, none⟩ q t = false := rfl

theorem explicit_elsewhere : covers (sample 2) 2 12 = true := by decide

theorem half_open_example :
    covers (sample 1) 1 9 = false ∧ covers (sample 1) 1 10 = true ∧
      covers (sample 1) 1 14 = true ∧ covers (sample 1) 1 15 = false := by decide

#print axioms equal_report_different_binding
#print axioms no_report_only_query
#print axioms publication_not_service_day
#print axioms missing_binding_does_not_cover
#print axioms explicit_elsewhere
#print axioms half_open_example

end Eosphorus.ReportingAppointment
