namespace Eosphorus.ResearchPromotion

/-- A bounded probe receipt.  Every field is supplied; no field is
authenticated and no scientific semantics are inferred by this model. -/
structure ProbeReceipt where
  revision : Nat
  scope : Nat
  metric : Nat
  comparator : Nat
  inputsFrozen : Bool
  requiredGatesPassed : Bool
  modelValidInScope : Bool
  empiricalObservation : Bool
  independentReplication : Bool
deriving DecidableEq, Repr

/-- An internal promotion binds the revision, tested scope, metric and
comparator and requires the supplied frozen-input and gate bits. -/
def InternalPromotion (receipt : ProbeReceipt)
    (revision scope metric comparator : Nat) : Prop :=
  receipt.revision = revision ∧
  receipt.scope = scope ∧
  receipt.metric = metric ∧
  receipt.comparator = comparator ∧
  receipt.inputsFrozen = true ∧
  receipt.requiredGatesPassed = true

instance (receipt : ProbeReceipt) (revision scope metric comparator : Nat) :
    Decidable (InternalPromotion receipt revision scope metric comparator) := by
  unfold InternalPromotion
  infer_instance

/-- This deliberately spare physical-support predicate adds three necessary
supplied conditions.  It is not a complete scientific validation standard. -/
def PhysicalSupport (receipt : ProbeReceipt)
    (revision scope metric comparator : Nat) : Prop :=
  InternalPromotion receipt revision scope metric comparator ∧
  receipt.modelValidInScope = true ∧
  receipt.empiricalObservation = true ∧
  receipt.independentReplication = true

instance (receipt : ProbeReceipt) (revision scope metric comparator : Nat) :
    Decidable (PhysicalSupport receipt revision scope metric comparator) := by
  unfold PhysicalSupport
  infer_instance

theorem physical_support_requires_internal
    {receipt : ProbeReceipt} {revision scope metric comparator : Nat}
    (supported : PhysicalSupport receipt revision scope metric comparator) :
    InternalPromotion receipt revision scope metric comparator :=
  supported.1

theorem physical_support_requires_model_validity
    {receipt : ProbeReceipt} {revision scope metric comparator : Nat}
    (supported : PhysicalSupport receipt revision scope metric comparator) :
    receipt.modelValidInScope = true :=
  supported.2.1

theorem physical_support_requires_empirical_observation
    {receipt : ProbeReceipt} {revision scope metric comparator : Nat}
    (supported : PhysicalSupport receipt revision scope metric comparator) :
    receipt.empiricalObservation = true :=
  supported.2.2.1

theorem physical_support_requires_independent_replication
    {receipt : ProbeReceipt} {revision scope metric comparator : Nat}
    (supported : PhysicalSupport receipt revision scope metric comparator) :
    receipt.independentReplication = true :=
  supported.2.2.2

theorem scope_mismatch_blocks_internal
    {receipt : ProbeReceipt} {revision scope metric comparator : Nat}
    (mismatch : receipt.scope ≠ scope) :
    ¬ InternalPromotion receipt revision scope metric comparator := by
  intro promoted
  exact mismatch promoted.2.1

theorem failed_required_gate_blocks_internal
    {receipt : ProbeReceipt} {revision scope metric comparator : Nat}
    (failed : receipt.requiredGatesPassed = false) :
    ¬ InternalPromotion receipt revision scope metric comparator := by
  intro promoted
  have passed : receipt.requiredGatesPassed = true := promoted.2.2.2.2.2
  have impossible : false = true := failed.symm.trans passed
  contradiction

/-- An honest internal promotion can coexist with no empirical observation or
independent replication.  It therefore does not entail physical support. -/
theorem internal_promotion_does_not_establish_physical_support :
    ∃ receipt : ProbeReceipt,
      InternalPromotion receipt 7 300 1 2 ∧
      ¬ PhysicalSupport receipt 7 300 1 2 := by
  exact ⟨⟨7, 300, 1, 2, true, true, true, false, false⟩, by decide, by decide⟩

/-- Passing numerical gates and violating the supplied validity condition are
logically compatible.  The example does not say that either field is true. -/
theorem numerical_success_can_coexist_with_invalid_model :
    ∃ receipt : ProbeReceipt,
      InternalPromotion receipt 7 300 1 2 ∧
      receipt.modelValidInScope = false := by
  exact ⟨⟨7, 300, 1, 2, true, true, false, false, false⟩, by decide, rfl⟩

/-- A supplied replication label can coexist with no supplied empirical
observation.  A serialization contract may preserve both fields; it does not
make the first evidence for the second. -/
theorem replication_label_does_not_establish_observation :
    ∃ receipt : ProbeReceipt,
      receipt.independentReplication = true ∧
      receipt.empiricalObservation = false ∧
      ¬ PhysicalSupport receipt 7 300 1 2 := by
  exact ⟨⟨7, 300, 1, 2, true, true, true, false, true⟩, rfl, rfl, by decide⟩

#print axioms physical_support_requires_internal
#print axioms physical_support_requires_model_validity
#print axioms physical_support_requires_empirical_observation
#print axioms physical_support_requires_independent_replication
#print axioms scope_mismatch_blocks_internal
#print axioms failed_required_gate_blocks_internal
#print axioms internal_promotion_does_not_establish_physical_support
#print axioms numerical_success_can_coexist_with_invalid_model
#print axioms replication_label_does_not_establish_observation

end Eosphorus.ResearchPromotion
