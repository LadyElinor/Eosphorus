import Commitment

namespace Eosphorus.CommitmentCases

open Eosphorus.Commitment

private def first : Configuration := ⟨1, 10⟩
private def changedThreshold : Configuration := ⟨2, 10⟩
private def missingLog : EvidenceReference := ⟨7, false, true⟩
private def availableLog : EvidenceReference := ⟨8, true, true⟩
private def syntheticLedger : EvidenceBatch := ⟨1200, 0⟩
private def packagedTest : RuntimeDependency := ⟨2, 3⟩
private def irrelevantReason : DecisionReceipt := ⟨1, true, false⟩
private def fittedReason : DecisionReceipt := ⟨1, true, true⟩

example : first ≠ changedThreshold := by decide
example : shallowCommit first = shallowCommit changedThreshold := by decide
example : completeCommit first ≠ completeCommit changedThreshold := by decide
example : ¬ Adequate shallowCommit := shallow_not_adequate
example : Adequate completeCommit := complete_is_adequate
example : ¬ Reviewable missingLog := by simp [Reviewable, missingLog]
example : Reviewable availableLog := by simp [Reviewable, availableLog]
example : ¬ ChainHistoryReviewable ⟨true, false⟩ := by
  exact predecessor_digest_alone_does_not_supply_history
example : ChainHistoryReviewable ⟨true, true⟩ := by
  simp [ChainHistoryReviewable]
example : ¬ WarrantsFieldClaim syntheticLedger := by
  simp [WarrantsFieldClaim, syntheticLedger]
example : ¬ ArtifactClosed [1, 2] [packagedTest] := by
  apply missing_dependency_refutes_closure (edge := packagedTest)
  · simp [packagedTest]
  · simp [packagedTest]
  · simp [packagedTest]
example : ArtifactClosed [1, 2, 3] [packagedTest] := by
  intro edge required consumer
  simp [packagedTest] at required
  subst edge
  simp
example : Runnable ⟨7, 1, 2⟩ := by simp [Runnable]
example : ¬ Runnable ⟨7, 4, 2⟩ := by simp [Runnable]
example : (⟨7, 1, 2⟩ : ContextualArtifact).content =
    (⟨7, 4, 2⟩ : ContextualArtifact).content := by decide
example : Runnable ⟨7, 4, 5⟩ := by simp [Runnable]
example : DeclaredRecordClosed [1] [irrelevantReason] := by
  simp [DeclaredRecordClosed, irrelevantReason]
example : ¬ SemanticallyAdequate [1] [irrelevantReason] := by
  simp [SemanticallyAdequate, irrelevantReason]
example : SemanticallyAdequate [1] [fittedReason] := by
  simp [SemanticallyAdequate, fittedReason]
example : ¬ InventoryExact [1] [1, 2] := by
  simp [InventoryExact]
example : InventoryExact [1, 2] [2, 1] := by
  intro item
  simp [or_comm]
example : ¬ KeyMatchCovered ⟨0, 0, 0⟩ := by decide
example : KeyMatchCovered ⟨7, 0, 7⟩ := by decide
example : ¬ KeyMatchCovered ⟨7, 1, 7⟩ := by decide
example : ¬ RequiredKeysMatch ⟨[1, 2], [1, 3], [1, 3], []⟩ := by decide
example : RequiredKeysMatch ⟨[1, 2], [1, 2, 3], [2, 1], []⟩ := by decide
example : ¬ RequiredKeysMatch ⟨[1, 2], [1, 2], [1, 2], [2]⟩ := by decide
example : AdmittedByCutoff 20 ⟨7, 20⟩ := by decide
example : ¬ AdmittedByCutoff 20 ⟨7, 21⟩ := by decide
example : ∃ first second : FreezeEntry,
    first.label = second.label ∧
    AdmittedByCutoff 20 first ∧
    ¬ AdmittedByCutoff 20 second := by
  exact equal_freeze_labels_do_not_transfer_admission

end Eosphorus.CommitmentCases
