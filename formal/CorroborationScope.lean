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

/-- A declared role is only one input to this deliberately strong local
independent-verifier gate. The model does not discover any separation. -/
def IndependentVerifierWarrant
    (roleDeclared distinctOperator distinctTrustRoot
      independentEvidencePath : Prop) : Prop :=
  roleDeclared ∧ distinctOperator ∧ distinctTrustRoot ∧
    independentEvidencePath

theorem verifier_role_alone_is_insufficient :
    ¬ IndependentVerifierWarrant True False False False := by
  simp [IndependentVerifierWarrant]

theorem independent_verifier_requires_distinct_operator
    {roleDeclared distinctOperator distinctTrustRoot
      independentEvidencePath : Prop}
    (h : IndependentVerifierWarrant roleDeclared distinctOperator
      distinctTrustRoot independentEvidencePath) : distinctOperator := by
  exact h.2.1

theorem independent_verifier_requires_distinct_trust_root
    {roleDeclared distinctOperator distinctTrustRoot
      independentEvidencePath : Prop}
    (h : IndependentVerifierWarrant roleDeclared distinctOperator
      distinctTrustRoot independentEvidencePath) : distinctTrustRoot := by
  exact h.2.2.1

theorem independent_verifier_requires_independent_evidence_path
    {roleDeclared distinctOperator distinctTrustRoot
      independentEvidencePath : Prop}
    (h : IndependentVerifierWarrant roleDeclared distinctOperator
      distinctTrustRoot independentEvidencePath) : independentEvidencePath := by
  exact h.2.2.2

def ReceiptTransferWarrant
    (payloadBound propositionBound contextBound : Prop) : Prop :=
  payloadBound ∧ propositionBound ∧ contextBound

theorem payload_integrity_alone_is_insufficient :
    ¬ ReceiptTransferWarrant True False False := by
  simp [ReceiptTransferWarrant]

theorem receipt_transfer_requires_proposition
    {payloadBound propositionBound contextBound : Prop}
    (h : ReceiptTransferWarrant payloadBound propositionBound contextBound) :
    propositionBound := by
  exact h.2.1

theorem receipt_transfer_requires_context
    {payloadBound propositionBound contextBound : Prop}
    (h : ReceiptTransferWarrant payloadBound propositionBound contextBound) :
    contextBound := by
  exact h.2.2

def ActionApprovalWarrant
    (confirmed gateBound actionBound targetBound : Prop) : Prop :=
  confirmed ∧ gateBound ∧ actionBound ∧ targetBound

theorem bare_confirmation_is_insufficient :
    ¬ ActionApprovalWarrant True False False False := by
  simp [ActionApprovalWarrant]

theorem action_approval_requires_target
    {confirmed gateBound actionBound targetBound : Prop}
    (h : ActionApprovalWarrant confirmed gateBound actionBound targetBound) :
    targetBound := by
  exact h.2.2.2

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
#print axioms verifier_role_alone_is_insufficient
#print axioms independent_verifier_requires_distinct_operator
#print axioms independent_verifier_requires_distinct_trust_root
#print axioms independent_verifier_requires_independent_evidence_path
#print axioms payload_integrity_alone_is_insufficient
#print axioms receipt_transfer_requires_proposition
#print axioms receipt_transfer_requires_context
#print axioms bare_confirmation_is_insufficient
#print axioms action_approval_requires_target
#print axioms missing_lower_bound_blocks_quantitative_warrant
#print axioms quantitative_warrant_requires_bound
#print axioms controlled_selector_requires_authority
#print axioms controlled_selector_requires_validation
#print axioms unverifiable_does_not_authorize
#print axioms scope_limit_blocks_pass

end CorroborationScope
