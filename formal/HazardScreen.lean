namespace Eosphorus.HazardScreen

/-- Supplied states for one conservative review screen.  `matched` records a
screening trigger; the other fields record separately established conditions.
The model authenticates none of them. -/
structure Screen where
  matched : Bool
  consentAbsent : Bool
  correctionLoopAbsent : Bool
  depletionObserved : Bool
deriving DecidableEq, Repr

def Triggered (screen : Screen) : Prop :=
  screen.matched = true

def NoConsentFinding (screen : Screen) : Prop :=
  Triggered screen ∧ screen.consentAbsent = true

def NoCorrectionFinding (screen : Screen) : Prop :=
  Triggered screen ∧ screen.correctionLoopAbsent = true

def DepletionFinding (screen : Screen) : Prop :=
  Triggered screen ∧ screen.depletionObserved = true

instance (screen : Screen) : Decidable (Triggered screen) := by
  unfold Triggered
  infer_instance

instance (screen : Screen) : Decidable (NoConsentFinding screen) := by
  unfold NoConsentFinding
  infer_instance

instance (screen : Screen) : Decidable (NoCorrectionFinding screen) := by
  unfold NoCorrectionFinding
  infer_instance

instance (screen : Screen) : Decidable (DepletionFinding screen) := by
  unfold DepletionFinding
  infer_instance

/-- A matching screen can coexist with evidence that the named condition was
not established. -/
theorem trigger_does_not_establish_no_consent :
    ∃ screen : Screen, Triggered screen ∧ ¬ NoConsentFinding screen := by
  exact ⟨⟨true, false, false, false⟩, rfl, by decide⟩

/-- Equal screening outcomes can accompany opposite hazard findings. -/
theorem same_trigger_does_not_fix_findings :
    ∃ first second : Screen,
      first.matched = second.matched ∧
      (¬ NoConsentFinding first ∧ ¬ NoCorrectionFinding first ∧
        ¬ DepletionFinding first) ∧
      (NoConsentFinding second ∧ NoCorrectionFinding second ∧
        DepletionFinding second) := by
  exact ⟨⟨true, false, false, false⟩, ⟨true, true, true, true⟩,
    rfl, by decide, by decide⟩

theorem no_consent_finding_requires_condition {screen : Screen}
    (finding : NoConsentFinding screen) :
    screen.consentAbsent = true := by
  exact finding.2

theorem no_correction_finding_requires_condition {screen : Screen}
    (finding : NoCorrectionFinding screen) :
    screen.correctionLoopAbsent = true := by
  exact finding.2

theorem depletion_finding_requires_condition {screen : Screen}
    (finding : DepletionFinding screen) :
    screen.depletionObserved = true := by
  exact finding.2

#print axioms trigger_does_not_establish_no_consent
#print axioms same_trigger_does_not_fix_findings
#print axioms no_consent_finding_requires_condition
#print axioms no_correction_finding_requires_condition
#print axioms depletion_finding_requires_condition

end Eosphorus.HazardScreen
