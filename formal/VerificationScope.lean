import Std

set_option autoImplicit false
namespace Eosphorus.VerificationScope

/-- A supplied receipt is indexed by revision and exact target.  The model does
not authenticate any field or invoke a proof kernel. -/
structure Receipt where
  revision : Nat
  target : Nat
  inputFingerprint : Nat
  artifactDigest : Nat
  built : Bool
  replayed : Bool
deriving DecidableEq, Repr

def Verifies (receipt : Receipt) (revision target input artifact : Nat) : Prop :=
  receipt.revision = revision ∧ receipt.target = target ∧
  receipt.inputFingerprint = input ∧ receipt.artifactDigest = artifact ∧
  receipt.built = true ∧ receipt.replayed = true

instance (receipt : Receipt) (revision target input artifact : Nat) :
    Decidable (Verifies receipt revision target input artifact) := by
  unfold Verifies
  infer_instance

theorem exact_receipt_verifies (revision target input artifact : Nat) :
    Verifies ⟨revision, target, input, artifact, true, true⟩
      revision target input artifact := by
  simp [Verifies]

theorem target_mismatch_blocks {receipt : Receipt} {revision target input artifact : Nat}
    (mismatch : receipt.target ≠ target) :
    ¬ Verifies receipt revision target input artifact := by
  intro verified
  exact mismatch verified.2.1

theorem artifact_mismatch_blocks
    {receipt : Receipt} {revision target input artifact : Nat}
    (mismatch : receipt.artifactDigest ≠ artifact) :
    ¬ Verifies receipt revision target input artifact := by
  intro verified
  exact mismatch verified.2.2.2.1

/-- A valid receipt for one dependency need not verify its consumer. -/
theorem dependency_receipt_does_not_transfer :
    ∃ receipt : Receipt,
      Verifies receipt 7 10 30 40 ∧ ¬ Verifies receipt 7 20 30 40 := by
  exact ⟨⟨7, 10, 30, 40, true, true⟩, by decide, by decide⟩

structure Run where
  exitCode : Nat
  receipts : List Receipt
deriving DecidableEq, Repr

def HasVerified (run : Run) (revision target input artifact : Nat) : Prop :=
  ∃ receipt ∈ run.receipts, Verifies receipt revision target input artifact

/-- A larger run can exit nonzero after producing a supplied exact-target
receipt.  This possibility neither authenticates nor invalidates the receipt. -/
theorem failed_run_can_contain_verified_target :
    ∃ run : Run, run.exitCode ≠ 0 ∧ HasVerified run 7 20 30 40 := by
  refine ⟨⟨137, [⟨7, 20, 30, 40, true, true⟩]⟩, by decide, ?_⟩
  exact ⟨⟨7, 20, 30, 40, true, true⟩, by simp, by decide⟩

/-- A study receipt binds the intended workload and evaluator material separately
from the conditions that could warrant a matched blinded-study claim.  Every
field remains supplied and unauthenticated. -/
structure StudyReceipt where
  revision : Nat
  workloadFingerprint : Nat
  evaluatorMaterialDigest : Nat
  inputsFrozen : Bool
  evaluatorWithheld : Bool
  observationsExecuted : Bool
  comparatorMatched : Bool
deriving DecidableEq, Repr

def WarrantedStudy (receipt : StudyReceipt)
    (revision workload evaluatorMaterial : Nat) : Prop :=
  receipt.revision = revision ∧
  receipt.workloadFingerprint = workload ∧
  receipt.evaluatorMaterialDigest = evaluatorMaterial ∧
  receipt.inputsFrozen = true ∧
  receipt.evaluatorWithheld = true ∧
  receipt.observationsExecuted = true ∧
  receipt.comparatorMatched = true

instance (receipt : StudyReceipt) (revision workload evaluatorMaterial : Nat) :
    Decidable (WarrantedStudy receipt revision workload evaluatorMaterial) := by
  unfold WarrantedStudy
  infer_instance

theorem exact_study_receipt_warrants
    (revision workload evaluatorMaterial : Nat) :
    WarrantedStudy
      ⟨revision, workload, evaluatorMaterial, true, true, true, true⟩
      revision workload evaluatorMaterial := by
  simp [WarrantedStudy]

/-- Exact bytes for public evaluator material can coexist with the absence of
blinding.  Integrity is therefore not a substitute for withheld evaluation. -/
theorem exposed_evaluator_material_is_not_blinding :
    ∃ receipt : StudyReceipt,
      receipt.inputsFrozen = true ∧ receipt.observationsExecuted = true ∧
      ¬ WarrantedStudy receipt 7 620 99 := by
  exact ⟨⟨7, 620, 99, true, false, true, true⟩, rfl, rfl, by decide⟩

/-- A complete proposed schedule can be bound while no observation has run. -/
theorem planned_slots_are_not_observations :
    ∃ receipt : StudyReceipt,
      receipt.inputsFrozen = true ∧ receipt.evaluatorWithheld = true ∧
      ¬ WarrantedStudy receipt 7 620 99 := by
  exact ⟨⟨7, 620, 99, true, true, false, true⟩, rfl, rfl, by decide⟩

structure Timing where
  separate : Nat
  bundle : Nat
deriving DecidableEq, Repr

def BundleFaster (timing : Timing) : Prop :=
  timing.bundle < timing.separate

instance (timing : Timing) : Decidable (BundleFaster timing) := by
  unfold BundleFaster
  infer_instance

/-- The measured ordering can reverse when the workload changes. -/
theorem workload_order_can_reverse :
    ∃ cold incremental : Timing,
      BundleFaster cold ∧ ¬ BundleFaster incremental := by
  exact ⟨⟨1884, 620⟩, ⟨818, 939⟩, by decide, by decide⟩

#print axioms exact_receipt_verifies
#print axioms target_mismatch_blocks
#print axioms artifact_mismatch_blocks
#print axioms dependency_receipt_does_not_transfer
#print axioms failed_run_can_contain_verified_target
#print axioms exact_study_receipt_warrants
#print axioms exposed_evaluator_material_is_not_blinding
#print axioms planned_slots_are_not_observations
#print axioms workload_order_can_reverse

end Eosphorus.VerificationScope
