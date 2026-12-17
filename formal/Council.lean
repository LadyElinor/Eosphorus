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

/-- A reported signal is grouped by one optional primary family even though
its receipt may retain several family labels. -/
inductive SignalKey where
  | family : Nat → SignalKey
  | unclassifiedLens : Nat → SignalKey
deriving DecidableEq, Repr

structure SignalReceipt where
  lens : Nat
  primaryFamily : Option Nat
  allFamilies : List Nat
  auditedOrigin : Option Nat
deriving DecidableEq, Repr

def apparentKey (receipt : SignalReceipt) : SignalKey :=
  match receipt.primaryFamily with
  | some family => .family family
  | none => .unclassifiedLens receipt.lens

def SharesFamily (first second : SignalReceipt) : Prop :=
  ∃ family, family ∈ first.allFamilies ∧ family ∈ second.allFamilies

def SharesAuditedOrigin (first second : SignalReceipt) : Prop :=
  ∃ origin,
    first.auditedOrigin = some origin ∧ second.auditedOrigin = some origin

/-- Different primary-family buckets can retain a recorded common family. -/
theorem apparent_separation_can_share_family :
    ∃ first second : SignalReceipt,
      apparentKey first ≠ apparentKey second ∧ SharesFamily first second := by
  refine ⟨⟨1, some 10, [10, 20], none⟩,
    ⟨2, some 20, [20], none⟩, ?_, ?_⟩
  · decide
  · exact ⟨20, by simp, by simp⟩

/-- Empty family lists receive different lens keys even when a separately
supplied audit gives both receipts the same origin. -/
theorem unclassified_keys_can_share_audited_origin :
    ∃ first second : SignalReceipt,
      apparentKey first ≠ apparentKey second ∧
      SharesAuditedOrigin first second := by
  refine ⟨⟨1, none, [], some 30⟩, ⟨2, none, [], some 30⟩, ?_, ?_⟩
  · decide
  · exact ⟨30, rfl, rfl⟩

#print axioms objection_revision_preserves_score
#print axioms same_score_does_not_fix_objection
#print axioms same_score_does_not_fix_readiness
#print axioms unchecked_evidence_blocks
#print axioms unanswered_objection_blocks
#print axioms missing_authority_blocks
#print axioms score_alone_is_insufficient
#print axioms apparent_separation_can_share_family
#print axioms unclassified_keys_can_share_audited_origin

end Eosphorus.Council
