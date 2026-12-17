import ResearchPromotion

namespace Eosphorus.ResearchPromotionCases

open Eosphorus.ResearchPromotion

private def localToy : ProbeReceipt :=
  ⟨7, 300, 1, 2, true, true, true, false, false⟩

private def failedNull : ProbeReceipt :=
  ⟨7, 300, 1, 2, true, false, true, false, false⟩

private def observedRepeat : ProbeReceipt :=
  ⟨7, 300, 1, 2, true, true, true, true, true⟩

example : InternalPromotion localToy 7 300 1 2 := by decide
example : ¬ PhysicalSupport localToy 7 300 1 2 := by decide
example : ¬ InternalPromotion failedNull 7 300 1 2 := by decide
example : ¬ InternalPromotion localToy 7 305 1 2 := by decide
example : ¬ InternalPromotion localToy 7 300 9 2 := by decide
example : ¬ InternalPromotion localToy 7 300 1 9 := by decide
example : PhysicalSupport observedRepeat 7 300 1 2 := by decide
example : InternalPromotion observedRepeat 7 300 1 2 := by
  exact physical_support_requires_internal (by decide)
example : ∃ receipt : ProbeReceipt,
    InternalPromotion receipt 7 300 1 2 ∧
    receipt.modelValidInScope = false := by
  exact numerical_success_can_coexist_with_invalid_model

end Eosphorus.ResearchPromotionCases
