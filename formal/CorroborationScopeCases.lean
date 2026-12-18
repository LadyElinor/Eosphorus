import CorroborationScope

open CorroborationScope

example : Corroborates True True := by
  exact ⟨trivial, trivial⟩

example : ¬ Corroborates True False := by
  exact independent_irrelevance_is_not_corroboration (by simp)

example : ¬ IndependenceWarrant False True := by
  exact no_overlap_alone_is_insufficient True

example : IndependenceWarrant True True := by
  simp [IndependenceWarrant]

example : ¬ IndependentVerifierWarrant True False False False := by
  exact verifier_role_alone_is_insufficient

example : IndependentVerifierWarrant True True True True := by
  simp [IndependentVerifierWarrant]

example : ¬ ReceiptTransferWarrant True False False := by
  exact payload_integrity_alone_is_insufficient

example : ReceiptTransferWarrant True True True := by
  simp [ReceiptTransferWarrant]

example : ¬ ActionApprovalWarrant True True True False := by
  simp [ActionApprovalWarrant]

example : ActionApprovalWarrant True True True True := by
  simp [ActionApprovalWarrant]

example : ¬ QuantitativeThresholdWarrant True False True := by
  exact missing_lower_bound_blocks_quantitative_warrant True True

example : QuantitativeThresholdWarrant True True True := by
  simp [QuantitativeThresholdWarrant]

example : ¬ SelectorHighConfidence True False True := by
  simp [SelectorHighConfidence]

example : SelectorHighConfidence True True True := by
  simp [SelectorHighConfidence]

example : ¬ AuthorityWarrant Effect.unverifiable True := by
  exact unverifiable_does_not_authorize True

example : EffectiveEffect Effect.pass true = Effect.review := by
  exact scope_limit_blocks_pass
