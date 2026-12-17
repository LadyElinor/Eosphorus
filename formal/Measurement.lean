namespace Eosphorus.Measurement

/-- A deliberately small interpretation field. `unknown` withholds judgment. -/
inductive Assessment where
  | unknown
  | allow
  | block
deriving DecidableEq, Repr

/-- The measurement and the judgment about it are separate fields.  `warrant`
is supplied; this model does not discover or authenticate one. -/
structure Report where
  measurement : Nat
  assessment : Assessment
  warrant : Bool
deriving DecidableEq, Repr

/-- Non-neutral assessments require the supplied warrant bit. -/
def Valid (report : Report) : Prop :=
  report.assessment ≠ .unknown → report.warrant = true

instance (report : Report) : Decidable (Valid report) := by
  unfold Valid
  infer_instance

def reviseAssessment (report : Report) (assessment : Assessment)
    (warrant : Bool) : Report :=
  { report with assessment, warrant }

theorem revision_preserves_measurement (report : Report)
    (assessment : Assessment) (warrant : Bool) :
    (reviseAssessment report assessment warrant).measurement = report.measurement := by
  rfl

/-- Equal findings do not determine a verdict. -/
theorem same_measurement_does_not_fix_assessment :
    ∃ first second : Report,
      first.measurement = second.measurement ∧
      first.assessment ≠ second.assessment := by
  exact ⟨⟨7, .allow, true⟩, ⟨7, .block, true⟩, rfl, by decide⟩

theorem nonneutral_requires_warrant {report : Report}
    (valid : Valid report) (nonneutral : report.assessment ≠ .unknown) :
    report.warrant = true :=
  valid nonneutral

theorem unwarranted_forces_unknown {report : Report}
    (valid : Valid report) (unwarranted : report.warrant = false) :
    report.assessment = .unknown := by
  cases assessment : report.assessment with
  | unknown => exact assessment
  | allow =>
    have nonneutral : report.assessment ≠ .unknown := by
      rw [assessment]
      decide
    have required := valid nonneutral
    have impossible : false = true := unwarranted.symm.trans required
    contradiction
  | block =>
    have nonneutral : report.assessment ≠ .unknown := by
      rw [assessment]
      decide
    have required := valid nonneutral
    have impossible : false = true := unwarranted.symm.trans required
    contradiction

/-- Matching measurements cannot transfer the validity of an assessment. -/
theorem measurement_equality_does_not_transfer_validity :
    ∃ first second : Report,
      first.measurement = second.measurement ∧ Valid first ∧ ¬ Valid second := by
  refine ⟨⟨7, .unknown, false⟩, ⟨7, .allow, false⟩, rfl, ?_, ?_⟩ <;> decide

#print axioms revision_preserves_measurement
#print axioms same_measurement_does_not_fix_assessment
#print axioms nonneutral_requires_warrant
#print axioms unwarranted_forces_unknown
#print axioms measurement_equality_does_not_transfer_validity

end Eosphorus.Measurement
