namespace Eosphorus.Commitment

/-- Two settings that may change the meaning of a run. -/
structure Configuration where
  threshold : Nat
  budget : Nat
deriving DecidableEq, Repr

/-- A deliberately weak receipt records only an outer tag.  A complete receipt
records both settings in this finite model. -/
inductive Receipt where
  | shallow (outerTag : Nat)
  | complete (threshold budget : Nat)
deriving DecidableEq, Repr

def shallowCommit (_ : Configuration) : Receipt := .shallow 1

def completeCommit (config : Configuration) : Receipt :=
  .complete config.threshold config.budget

/-- A commitment is adequate for these settings when equal receipts force the
underlying configurations to be equal. -/
def Adequate (commit : Configuration → Receipt) : Prop :=
  ∀ first second, commit first = commit second → first = second

theorem shallow_collision :
    ∃ first second : Configuration,
      first ≠ second ∧ shallowCommit first = shallowCommit second := by
  exact ⟨⟨1, 10⟩, ⟨2, 10⟩, by decide, rfl⟩

theorem shallow_not_adequate : ¬ Adequate shallowCommit := by
  intro adequate
  have different : (⟨1, 10⟩ : Configuration) ≠ ⟨2, 10⟩ := by decide
  exact different (adequate _ _ rfl)

theorem complete_is_adequate : Adequate completeCommit := by
  intro first second same
  cases first with
  | mk firstThreshold firstBudget =>
    cases second with
    | mk secondThreshold secondBudget =>
      simp [completeCommit] at same
      cases same with
      | intro thresholds budgets =>
        cases thresholds
        cases budgets
        rfl

theorem adequate_recovers_configuration {commit : Configuration → Receipt}
    (adequate : Adequate commit) {first second : Configuration}
    (same : commit first = commit second) : first = second :=
  adequate first second same

/-- A locator can be present without making the referenced item available or
relevant to the proposition under review. -/
structure EvidenceReference where
  locator : Nat
  resolvable : Bool
  relevant : Bool
deriving DecidableEq, Repr

def Reviewable (reference : EvidenceReference) : Prop :=
  reference.resolvable = true ∧ reference.relevant = true

theorem locator_presence_does_not_imply_reviewable :
    ∃ reference : EvidenceReference,
      reference.locator = 7 ∧ ¬ Reviewable reference := by
  exact ⟨⟨7, false, true⟩, rfl, by simp [Reviewable]⟩

theorem reviewable_requires_resolution {reference : EvidenceReference}
    (reviewable : Reviewable reference) : reference.resolvable = true :=
  reviewable.1

/-- A receipt can name a predecessor digest without retaining the predecessor
needed to traverse the history. -/
structure ReceiptLink where
  previousDigestPresent : Bool
  predecessorAvailable : Bool
deriving DecidableEq, Repr

def ChainHistoryReviewable (link : ReceiptLink) : Prop :=
  link.previousDigestPresent = true ∧ link.predecessorAvailable = true

theorem predecessor_digest_alone_does_not_supply_history :
    ¬ ChainHistoryReviewable ⟨true, false⟩ := by
  simp [ChainHistoryReviewable]

theorem chain_history_requires_available_predecessor {link : ReceiptLink}
    (reviewable : ChainHistoryReviewable link) :
    link.predecessorAvailable = true :=
  reviewable.2

/-- Repetition inside a simulation does not turn a batch into a field
observation.  Simulations can still test code and logical consequences. -/
structure EvidenceBatch where
  simulationRows : Nat
  fieldRows : Nat
deriving DecidableEq, Repr

def WarrantsFieldClaim (batch : EvidenceBatch) : Prop :=
  batch.fieldRows > 0

theorem simulations_alone_do_not_warrant_field (rows : Nat) :
    ¬ WarrantsFieldClaim ⟨rows, 0⟩ := by
  simp [WarrantsFieldClaim]

/-- An artifact is closed relative to a supplied dependency relation when every
included consumer has each of its declared dependencies.  The relation is an
input: this definition does not discover imports or attest the files. -/
structure RuntimeDependency where
  consumer : Nat
  dependency : Nat
deriving DecidableEq, Repr

def ArtifactClosed (members : List Nat)
    (requirements : List RuntimeDependency) : Prop :=
  ∀ edge, edge ∈ requirements → edge.consumer ∈ members →
    edge.dependency ∈ members

theorem missing_dependency_refutes_closure
    {members : List Nat} {requirements : List RuntimeDependency}
    {edge : RuntimeDependency}
    (required : edge ∈ requirements) (consumer : edge.consumer ∈ members)
    (missing : edge.dependency ∉ members) :
    ¬ ArtifactClosed members requirements := by
  intro closed
  exact missing (closed edge required consumer)

theorem closure_supplies_declared_dependency
    {members : List Nat} {requirements : List RuntimeDependency}
    (closed : ArtifactClosed members requirements)
    {edge : RuntimeDependency} (required : edge ∈ requirements)
    (consumer : edge.consumer ∈ members) : edge.dependency ∈ members :=
  closed edge required consumer

theorem included_consumer_does_not_imply_artifact_closure :
    ∃ members : List Nat, ∃ requirements : List RuntimeDependency,
      2 ∈ members ∧ ¬ ArtifactClosed members requirements := by
  exact ⟨[1, 2], [⟨2, 3⟩], by decide,
    missing_dependency_refutes_closure (edge := ⟨2, 3⟩)
      (by decide) (by decide) (by decide)⟩

/-- A deliberately small context model for a location-sensitive artifact.
`content` stands for unchanged bytes.  The dependency target is modeled as one
slot after the consumer's location; real path resolution is outside Lean. -/
structure ContextualArtifact where
  content : Nat
  location : Nat
  dependencyTarget : Nat
deriving DecidableEq, Repr

def Runnable (artifact : ContextualArtifact) : Prop :=
  artifact.location + 1 = artifact.dependencyTarget

/-- Equal content does not imply equal runnability when location-sensitive
context changes. -/
theorem same_content_does_not_imply_same_runnability :
    ∃ first second : ContextualArtifact,
      first.content = second.content ∧ Runnable first ∧ ¬ Runnable second := by
  exact ⟨⟨7, 1, 2⟩, ⟨7, 4, 2⟩, rfl,
    by simp [Runnable], by simp [Runnable]⟩

/-- Rebinding the supplied dependency target to the relocated context restores
the narrow predicate in this model. -/
theorem rebinding_restores_small_context (content location : Nat) :
    Runnable ⟨content, location, location + 1⟩ := by
  rfl

/-- A closed-world decision receipt.  The relevance field is supplied; the
model does not infer semantic fit from the text of the reason. -/
structure DecisionReceipt where
  item : Nat
  reasonPresent : Bool
  relevant : Bool
deriving DecidableEq, Repr

def DeclaredRecordClosed (inventory : List Nat)
    (receipts : List DecisionReceipt) : Prop :=
  ∀ item, item ∈ inventory → ∃ receipt, receipt ∈ receipts ∧
    receipt.item = item ∧ receipt.reasonPresent = true

def SemanticallyAdequate (inventory : List Nat)
    (receipts : List DecisionReceipt) : Prop :=
  ∀ item, item ∈ inventory → ∃ receipt, receipt ∈ receipts ∧
    receipt.item = item ∧ receipt.reasonPresent = true ∧
    receipt.relevant = true

def InventoryExact (declared actual : List Nat) : Prop :=
  ∀ item, item ∈ declared ↔ item ∈ actual

/-- A nonblank but irrelevant reason can satisfy the structural record gate. -/
theorem structural_closure_does_not_imply_semantic_adequacy :
    ∃ inventory receipts,
      DeclaredRecordClosed inventory receipts ∧
      ¬ SemanticallyAdequate inventory receipts := by
  refine ⟨[1], [⟨1, true, false⟩], ?_, ?_⟩
  · simp [DeclaredRecordClosed]
  · simp [SemanticallyAdequate]

/-- A record can cover its entire declared inventory while that declaration
omits an item in a separately supplied account of the actual world. -/
theorem declared_closure_does_not_imply_inventory_exactness :
    ∃ declared actual receipts,
      DeclaredRecordClosed declared receipts ∧
      ¬ InventoryExact declared actual := by
  refine ⟨[1], [1, 2], [⟨1, true, true⟩], ?_, ?_⟩
  · simp [DeclaredRecordClosed]
  · simp [InventoryExact]

theorem semantic_adequacy_implies_declared_closure
    {inventory : List Nat} {receipts : List DecisionReceipt}
    (adequate : SemanticallyAdequate inventory receipts) :
    DeclaredRecordClosed inventory receipts := by
  intro item included
  obtain ⟨receipt, present, same, reason, _⟩ := adequate item included
  exact ⟨receipt, present, same, reason⟩

/-- A summary-key receipt needs a positive declared coverage floor.  A zero
mismatch count is otherwise compatible with comparing no keys at all. -/
structure KeyMatchReceipt where
  sharedKeys : Nat
  mismatchedSharedKeys : Nat
  minimumSharedKeys : Nat
deriving DecidableEq, Repr

def KeyMatchCovered (receipt : KeyMatchReceipt) : Prop :=
  0 < receipt.minimumSharedKeys ∧
  receipt.minimumSharedKeys ≤ receipt.sharedKeys ∧
  receipt.mismatchedSharedKeys = 0

instance (receipt : KeyMatchReceipt) : Decidable (KeyMatchCovered receipt) := by
  unfold KeyMatchCovered
  infer_instance

theorem zero_shared_keys_do_not_establish_coverage :
    ¬ KeyMatchCovered ⟨0, 0, 0⟩ := by decide

theorem no_mismatch_can_be_vacuous :
    ∃ receipt : KeyMatchReceipt,
      receipt.mismatchedSharedKeys = 0 ∧ ¬ KeyMatchCovered receipt := by
  exact ⟨⟨0, 0, 0⟩, rfl, by decide⟩

theorem covered_key_match_requires_positive_floor
    {receipt : KeyMatchReceipt} (covered : KeyMatchCovered receipt) :
    0 < receipt.minimumSharedKeys :=
  covered.1

/-- A positive count is still weaker than naming the required fields.  This
small model uses natural numbers as field identifiers. -/
structure RequiredKeyReceipt where
  requiredKeys : List Nat
  keysA : List Nat
  keysB : List Nat
  mismatchedKeys : List Nat
deriving DecidableEq, Repr

def RequiredKeysMatch (receipt : RequiredKeyReceipt) : Prop :=
  receipt.requiredKeys ≠ [] ∧
  ∀ key ∈ receipt.requiredKeys,
    key ∈ receipt.keysA ∧
    key ∈ receipt.keysB ∧
    key ∉ receipt.mismatchedKeys

instance (receipt : RequiredKeyReceipt) : Decidable (RequiredKeysMatch receipt) := by
  unfold RequiredKeysMatch
  infer_instance

theorem equal_key_counts_do_not_establish_required_identity :
    ¬ RequiredKeysMatch ⟨[1, 2], [1, 3], [1, 3], []⟩ := by decide

theorem empty_required_keys_do_not_establish_exact_coverage :
    ¬ RequiredKeysMatch ⟨[], [1], [1], []⟩ := by decide

theorem named_required_keys_can_match :
    RequiredKeysMatch ⟨[1, 2], [1, 2, 3], [2, 1], []⟩ := by decide

theorem required_key_mismatch_blocks_exact_coverage :
    ¬ RequiredKeysMatch ⟨[1, 2], [1, 2], [1, 2], [2]⟩ := by decide

/-- An item's label does not place its observation before a supplied cutoff. -/
structure FreezeEntry where
  label : Nat
  observedAt : Nat
deriving DecidableEq, Repr

def AdmittedByCutoff (cutoff : Nat) (entry : FreezeEntry) : Prop :=
  entry.observedAt ≤ cutoff

instance (cutoff : Nat) (entry : FreezeEntry) :
    Decidable (AdmittedByCutoff cutoff entry) := by
  unfold AdmittedByCutoff
  infer_instance

theorem post_cut_entry_is_not_admitted
    {cutoff : Nat} {entry : FreezeEntry}
    (post : cutoff < entry.observedAt) :
    ¬ AdmittedByCutoff cutoff entry := by
  intro admitted
  exact (Nat.not_lt_of_ge admitted) post

theorem equal_freeze_labels_do_not_transfer_admission :
    ∃ first second : FreezeEntry,
      first.label = second.label ∧
      AdmittedByCutoff 20 first ∧
      ¬ AdmittedByCutoff 20 second := by
  exact ⟨⟨7, 19⟩, ⟨7, 21⟩, rfl, by decide, by decide⟩

#print axioms shallow_collision
#print axioms shallow_not_adequate
#print axioms complete_is_adequate
#print axioms adequate_recovers_configuration
#print axioms locator_presence_does_not_imply_reviewable
#print axioms reviewable_requires_resolution
#print axioms predecessor_digest_alone_does_not_supply_history
#print axioms chain_history_requires_available_predecessor
#print axioms simulations_alone_do_not_warrant_field
#print axioms missing_dependency_refutes_closure
#print axioms closure_supplies_declared_dependency
#print axioms included_consumer_does_not_imply_artifact_closure
#print axioms same_content_does_not_imply_same_runnability
#print axioms rebinding_restores_small_context
#print axioms structural_closure_does_not_imply_semantic_adequacy
#print axioms declared_closure_does_not_imply_inventory_exactness
#print axioms semantic_adequacy_implies_declared_closure
#print axioms zero_shared_keys_do_not_establish_coverage
#print axioms no_mismatch_can_be_vacuous
#print axioms covered_key_match_requires_positive_floor
#print axioms equal_key_counts_do_not_establish_required_identity
#print axioms empty_required_keys_do_not_establish_exact_coverage
#print axioms named_required_keys_can_match
#print axioms required_key_mismatch_blocks_exact_coverage
#print axioms post_cut_entry_is_not_admitted
#print axioms equal_freeze_labels_do_not_transfer_admission

end Eosphorus.Commitment
