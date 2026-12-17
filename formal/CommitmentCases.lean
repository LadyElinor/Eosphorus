import Commitment

namespace Eosphorus.CommitmentCases

open Eosphorus.Commitment

private def first : Configuration := ⟨1, 10⟩
private def changedThreshold : Configuration := ⟨2, 10⟩
private def missingLog : EvidenceReference := ⟨7, false, true⟩
private def availableLog : EvidenceReference := ⟨8, true, true⟩
private def syntheticLedger : EvidenceBatch := ⟨1200, 0⟩

example : first ≠ changedThreshold := by decide
example : shallowCommit first = shallowCommit changedThreshold := by decide
example : completeCommit first ≠ completeCommit changedThreshold := by decide
example : ¬ Adequate shallowCommit := shallow_not_adequate
example : Adequate completeCommit := complete_is_adequate
example : ¬ Reviewable missingLog := by simp [Reviewable, missingLog]
example : Reviewable availableLog := by simp [Reviewable, availableLog]
example : ¬ WarrantsFieldClaim syntheticLedger := by
  simp [WarrantsFieldClaim, syntheticLedger]

end Eosphorus.CommitmentCases
