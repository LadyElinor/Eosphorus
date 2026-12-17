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

def IndependenceWarrant
    (externalWitness noDetectedOverlap : Prop) : Prop :=
  externalWitness ∧ noDetectedOverlap

theorem no_overlap_alone_is_insufficient (noDetectedOverlap : Prop) :
    ¬ IndependenceWarrant False noDetectedOverlap := by
  simp [IndependenceWarrant]

theorem independence_requires_external_witness
    {externalWitness noDetectedOverlap : Prop}
    (h : IndependenceWarrant externalWitness noDetectedOverlap) :
    externalWitness := by
  exact h.1

def QuantitativeThresholdWarrant
    (validated hasLowerBound clearsThreshold : Prop) : Prop :=
  validated ∧ hasLowerBound ∧ clearsThreshold

theorem missing_lower_bound_blocks_quantitative_warrant
    (validated clearsThreshold : Prop) :
    ¬ QuantitativeThresholdWarrant validated False clearsThreshold := by
  simp [QuantitativeThresholdWarrant]

theorem quantitative_warrant_requires_bound
    {validated hasLowerBound clearsThreshold : Prop}
    (h : QuantitativeThresholdWarrant validated hasLowerBound clearsThreshold) :
    hasLowerBound := by
  exact h.2.1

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
#print axioms no_overlap_alone_is_insufficient
#print axioms independence_requires_external_witness
#print axioms missing_lower_bound_blocks_quantitative_warrant
#print axioms quantitative_warrant_requires_bound
#print axioms controlled_selector_requires_authority
#print axioms controlled_selector_requires_validation
#print axioms unverifiable_does_not_authorize
#print axioms scope_limit_blocks_pass

end CorroborationScope
