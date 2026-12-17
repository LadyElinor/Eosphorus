namespace Eosphorus.Council

/-- A council readout keeps its aggregate finding separate from three supplied
conditions for action.  The model neither computes the score nor decides when
an objection has been answered. -/
structure Readout where
  score : Nat
  evidenceChecked : Bool
  unansweredObjection : Bool
  actAuthority : Bool
deriving DecidableEq, Repr

/-- A deliberately strict readiness rule for the example: checked case
evidence, no unanswered objection and current authority are all required. -/
def Ready (readout : Readout) : Prop :=
  readout.evidenceChecked = true ∧
  readout.unansweredObjection = false ∧
  readout.actAuthority = true

instance (readout : Readout) : Decidable (Ready readout) := by
  unfold Ready
  infer_instance

def reviseObjection (readout : Readout) (unanswered : Bool) : Readout :=
  { readout with unansweredObjection := unanswered }

theorem objection_revision_preserves_score (readout : Readout)
    (unanswered : Bool) :
    (reviseObjection readout unanswered).score = readout.score := by
  rfl

/-- Equal aggregate scores can conceal different objection states. -/
theorem same_score_does_not_fix_objection :
    ∃ first second : Readout,
      first.score = second.score ∧
      first.unansweredObjection ≠ second.unansweredObjection := by
  exact ⟨⟨9, true, false, true⟩, ⟨9, true, true, true⟩, rfl, by decide⟩

/-- Equal scores do not transfer readiness for action. -/
theorem same_score_does_not_fix_readiness :
    ∃ first second : Readout,
      first.score = second.score ∧ Ready first ∧ ¬ Ready second := by
  refine ⟨⟨9, true, false, true⟩, ⟨9, true, true, true⟩, rfl, ?_, ?_⟩ <;> decide

theorem unchecked_evidence_blocks {readout : Readout}
    (unchecked : readout.evidenceChecked = false) : ¬ Ready readout := by
  intro ready
  have impossible : false = true := unchecked.symm.trans ready.1
  contradiction

theorem unanswered_objection_blocks {readout : Readout}
    (unanswered : readout.unansweredObjection = true) : ¬ Ready readout := by
  intro ready
  have impossible : true = false := unanswered.symm.trans ready.2.1
  contradiction

theorem missing_authority_blocks {readout : Readout}
    (missing : readout.actAuthority = false) : ¬ Ready readout := by
  intro ready
  have impossible : false = true := missing.symm.trans ready.2.2
  contradiction

/-- For every aggregate score there is a readout that is not action-ready. -/
theorem score_alone_is_insufficient (score : Nat) :
    ∃ readout : Readout, readout.score = score ∧ ¬ Ready readout := by
  exact ⟨⟨score, false, false, false⟩, rfl, unchecked_evidence_blocks rfl⟩

#print axioms objection_revision_preserves_score
#print axioms same_score_does_not_fix_objection
#print axioms same_score_does_not_fix_readiness
#print axioms unchecked_evidence_blocks
#print axioms unanswered_objection_blocks
#print axioms missing_authority_blocks
#print axioms score_alone_is_insufficient

end Eosphorus.Council
