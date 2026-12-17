namespace CorroborationScope

def Corroborates (independent relevant : Prop) : Prop :=
  independent ∧ relevant

theorem corroboration_requires_independence
    {independent relevant : Prop}
    (h : Corroborates independent relevant) : independent := by
  exact h.1

theorem corroboration_requires_relevance
    {independent relevant : Prop}
    (h : Corroborates independent relevant) : relevant := by
  exact h.2

theorem independent_irrelevance_is_not_corroboration
    {independent relevant : Prop}
    (hr : ¬ relevant) :
    ¬ Corroborates independent relevant := by
  intro h
  exact hr h.2

def SelectorHighConfidence
    (proposerControlled currentAuthority independentlyValidated : Prop) : Prop :=
  independentlyValidated ∧ (¬ proposerControlled ∨ currentAuthority)

theorem controlled_selector_requires_authority
    {currentAuthority independentlyValidated : Prop}
    (h : SelectorHighConfidence True currentAuthority independentlyValidated) :
    currentAuthority := by
  rcases h.2 with hnot | ha
  · exact False.elim (hnot trivial)
  · exact ha

theorem controlled_selector_requires_validation
    {currentAuthority independentlyValidated : Prop}
    (h : SelectorHighConfidence True currentAuthority independentlyValidated) :
    independentlyValidated := by
  exact h.1

inductive Effect where
  | pass
  | review
  | block
  | unverifiable
  deriving DecidableEq, Repr

def AuthorityWarrant (effect : Effect) (authorityResolved : Prop) : Prop :=
  effect = Effect.pass ∧ authorityResolved

theorem unverifiable_does_not_authorize (authorityResolved : Prop) :
    ¬ AuthorityWarrant Effect.unverifiable authorityResolved := by
  intro h
  cases h.1

def EffectiveEffect (reported : Effect) (hasScopeLimit : Bool) : Effect :=
  if reported = Effect.pass ∧ hasScopeLimit = true then Effect.review else reported

theorem scope_limit_blocks_pass :
    EffectiveEffect Effect.pass true = Effect.review := by
  simp [EffectiveEffect]

#print axioms corroboration_requires_independence
#print axioms corroboration_requires_relevance
#print axioms independent_irrelevance_is_not_corroboration
#print axioms controlled_selector_requires_authority
#print axioms controlled_selector_requires_validation
#print axioms unverifiable_does_not_authorize
#print axioms scope_limit_blocks_pass

end CorroborationScope
