import CorroborationScope

open CorroborationScope

example : Corroborates True True := by
  exact ⟨trivial, trivial⟩

example : ¬ Corroborates True False := by
  exact independent_irrelevance_is_not_corroboration (by simp)

example : ¬ SelectorHighConfidence True False True := by
  simp [SelectorHighConfidence]

example : SelectorHighConfidence True True True := by
  simp [SelectorHighConfidence]

example : ¬ AuthorityWarrant Effect.unverifiable True := by
  exact unverifiable_does_not_authorize True

example : EffectiveEffect Effect.pass true = Effect.review := by
  exact scope_limit_blocks_pass
