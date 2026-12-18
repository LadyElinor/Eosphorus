namespace Eosphorus.StudyRegistration

/-- A supplied receipt for one bounded study matrix.  The fields are not
authenticated, and the predicates below are necessary distinctions rather
than a complete scientific validation standard. -/
structure StudyReceipt where
  protocolReady : Bool
  externallyTimestamped : Bool
  registrationIdBound : Bool
  modelManifestComplete : Bool
  expectedCells : Nat
  completedCells : Nat
  noncompletedCells : Nat
  realModelCalls : Nat
  analysisFinalized : Bool
deriving DecidableEq, Repr

def Registered (receipt : StudyReceipt) : Prop :=
  receipt.protocolReady = true ∧
  receipt.externallyTimestamped = true ∧
  receipt.registrationIdBound = true

def LedgerComplete (receipt : StudyReceipt) : Prop :=
  receipt.expectedCells > 0 ∧
  receipt.completedCells + receipt.noncompletedCells = receipt.expectedCells

def ExecutedRegisteredMatrix (receipt : StudyReceipt) : Prop :=
  Registered receipt ∧
  receipt.modelManifestComplete = true ∧
  receipt.realModelCalls > 0 ∧
  LedgerComplete receipt

def ResultReady (receipt : StudyReceipt) : Prop :=
  ExecutedRegisteredMatrix receipt ∧ receipt.analysisFinalized = true

instance (receipt : StudyReceipt) : Decidable (Registered receipt) := by
  unfold Registered
  infer_instance

instance (receipt : StudyReceipt) : Decidable (LedgerComplete receipt) := by
  unfold LedgerComplete
  infer_instance

instance (receipt : StudyReceipt) : Decidable (ExecutedRegisteredMatrix receipt) := by
  unfold ExecutedRegisteredMatrix
  infer_instance

instance (receipt : StudyReceipt) : Decidable (ResultReady receipt) := by
  unfold ResultReady
  infer_instance

theorem result_ready_requires_registration
    {receipt : StudyReceipt} (ready : ResultReady receipt) :
    Registered receipt :=
  ready.1.1

theorem result_ready_requires_analysis
    {receipt : StudyReceipt} (ready : ResultReady receipt) :
    receipt.analysisFinalized = true :=
  ready.2

theorem zero_real_model_calls_block_execution
    {receipt : StudyReceipt} (zero : receipt.realModelCalls = 0) :
    ¬ ExecutedRegisteredMatrix receipt := by
  intro executed
  have positive : receipt.realModelCalls > 0 := executed.2.2.1
  rw [zero] at positive
  exact (Nat.not_lt_zero 0) positive

theorem retained_noncompletion_can_close_ledger
    {receipt : StudyReceipt}
    (positive : receipt.expectedCells > 0)
    (accounted : receipt.completedCells + receipt.noncompletedCells =
      receipt.expectedCells) :
    LedgerComplete receipt :=
  ⟨positive, accounted⟩

/-- A prepared protocol with no supplied external registration act is a direct
counterexample to promotion from readiness to registration. -/
theorem ready_protocol_does_not_entail_registration :
    ∃ receipt : StudyReceipt,
      receipt.protocolReady = true ∧ ¬ Registered receipt := by
  exact ⟨⟨true, false, false, false, 720, 0, 0, 0, false⟩, rfl, by decide⟩

/-- Registration and execution are separate boundaries. -/
theorem registration_does_not_entail_execution :
    ∃ receipt : StudyReceipt,
      Registered receipt ∧ ¬ ExecutedRegisteredMatrix receipt := by
  exact ⟨⟨true, true, true, false, 720, 0, 0, 0, false⟩, by decide, by decide⟩

#print axioms result_ready_requires_registration
#print axioms result_ready_requires_analysis
#print axioms zero_real_model_calls_block_execution
#print axioms retained_noncompletion_can_close_ledger
#print axioms ready_protocol_does_not_entail_registration
#print axioms registration_does_not_entail_execution

end Eosphorus.StudyRegistration
