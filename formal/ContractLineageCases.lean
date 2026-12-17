import ContractLineage

namespace Eosphorus.ContractLineageCases

open Eosphorus.ContractLineage

example : CurrentAccepts 2 22 ⟨2, 22, 7, 2, true⟩ := by
  simp [CurrentAccepts]

example : ¬ CurrentAccepts 2 22 ⟨1, 11, 7, 1, true⟩ := by
  simp [CurrentAccepts]

example : HistoricallyReviewable [1, 2] ⟨1, 11, 7, 1, true⟩ := by
  simp [HistoricallyReviewable]

example : ¬ HistoricallyReviewable [2] ⟨1, 11, 7, 1, true⟩ := by
  simp [HistoricallyReviewable]

example : ¬ HistoricallyReviewable [1] ⟨1, 11, 7, 1, false⟩ := by
  simp [HistoricallyReviewable]

example : (⟨1, 11, 7, 1, true⟩ : Receipt).payloadDigest =
    (⟨2, 22, 7, 2, true⟩ : Receipt).payloadDigest := by rfl

example : (⟨1, 11, 7, 1, true⟩ : Receipt).archiveDigest ≠
    (⟨2, 22, 7, 2, true⟩ : Receipt).archiveDigest := by simp

example : ¬ CurrentAccepts 2 22 ⟨2, 22, 7, 1, true⟩ := by
  simp [CurrentAccepts]

end Eosphorus.ContractLineageCases

