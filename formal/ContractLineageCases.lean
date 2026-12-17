import ContractLineage

namespace Eosphorus.ContractLineageCases

open Eosphorus.ContractLineage

example : CurrentAccepts 2 22 ⟨2, 22, 7, 2, true⟩ := by decide

example : ¬ CurrentAccepts 2 22 ⟨1, 11, 7, 1, true⟩ := by decide

example : HistoricallyReviewable [1, 2] ⟨1, 11, 7, 1, true⟩ := by decide

example : ¬ HistoricallyReviewable [2] ⟨1, 11, 7, 1, true⟩ := by decide

example : ¬ HistoricallyReviewable [1] ⟨1, 11, 7, 1, false⟩ := by decide

example : (⟨1, 11, 7, 1, true⟩ : Receipt).payloadDigest =
    (⟨2, 22, 7, 2, true⟩ : Receipt).payloadDigest := by decide

example : (⟨1, 11, 7, 1, true⟩ : Receipt).archiveDigest ≠
    (⟨2, 22, 7, 2, true⟩ : Receipt).archiveDigest := by decide

example : ¬ CurrentAccepts 2 22 ⟨2, 22, 7, 1, true⟩ := by decide

end Eosphorus.ContractLineageCases

