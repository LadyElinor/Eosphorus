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

/-- A missing measurement and an observed zero are different states. -/
inductive Observation where
  | missing
  | observed (value : Nat)
deriving DecidableEq, Repr

/-- A favorable score is inverted only when it was observed.  The subtraction
is clamped by `min`; this is arithmetic, not a calibration claim. -/
def invertedGoodScoreRisk (weight : Nat) : Observation → Option Nat
  | .missing => none
  | .observed score => some (weight - min score weight)

/-- Stability is an observed comparison, not a default attached to one run. -/
def repeatedAgreement {α : Type} [DecidableEq α] (first : α) : Option α → Option Bool
  | none => none
  | some repeated => some (decide (repeated = first))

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
  | unknown => rfl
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

theorem missing_score_stays_unknown (weight : Nat) :
    invertedGoodScoreRisk weight .missing = none := by
  rfl

theorem observed_zero_is_not_missing :
    Observation.observed 0 ≠ .missing := by
  decide

theorem zero_good_score_has_full_risk (weight : Nat) :
    invertedGoodScoreRisk weight (.observed 0) = some weight := by
  simp [invertedGoodScoreRisk]

theorem full_good_score_has_zero_risk (weight : Nat) :
    invertedGoodScoreRisk weight (.observed weight) = some 0 := by
  simp [invertedGoodScoreRisk]

theorem single_run_has_no_stability_observation {α : Type} [DecidableEq α]
    (first : α) : repeatedAgreement first none = none := by
  rfl

theorem equal_repeat_observes_agreement {α : Type} [DecidableEq α]
    (first : α) : repeatedAgreement first (some first) = some true := by
  simp [repeatedAgreement]

theorem unequal_repeat_observes_disagreement {α : Type} [DecidableEq α]
    (first repeated : α) (different : repeated ≠ first) :
    repeatedAgreement first (some repeated) = some false := by
  simp [repeatedAgreement, different]

#print axioms revision_preserves_measurement
#print axioms same_measurement_does_not_fix_assessment
#print axioms nonneutral_requires_warrant
#print axioms unwarranted_forces_unknown
#print axioms measurement_equality_does_not_transfer_validity
#print axioms missing_score_stays_unknown
#print axioms observed_zero_is_not_missing
#print axioms zero_good_score_has_full_risk
#print axioms full_good_score_has_zero_risk
#print axioms single_run_has_no_stability_observation
#print axioms equal_repeat_observes_agreement
#print axioms unequal_repeat_observes_disagreement

end Eosphorus.Measurement
