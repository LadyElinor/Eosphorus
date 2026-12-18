namespace Eosphorus.ArtifactBinding

/-- A supplied observation about one retained artifact.  Strings stand for
identifiers already obtained by some external parser or hashing procedure. -/
structure ArtifactReceipt where
  present : Bool
  sizeBytes : Nat
  declaredDigest : String
  observedDigest : String
  declaredFormat : String
  observedFormat : String
  declaredRevision : String
  observedRevision : String
deriving DecidableEq, Repr

def PresenceCheckPassed (receipt : ArtifactReceipt) : Prop :=
  receipt.present = true ∧ 0 < receipt.sizeBytes

def DigestBound (receipt : ArtifactReceipt) : Prop :=
  receipt.declaredDigest ≠ "" ∧
  receipt.declaredDigest = receipt.observedDigest

def FormatBound (receipt : ArtifactReceipt) : Prop :=
  receipt.declaredFormat ≠ "" ∧
  receipt.declaredFormat = receipt.observedFormat

def RevisionBound (receipt : ArtifactReceipt) : Prop :=
  receipt.declaredRevision ≠ "" ∧
  receipt.declaredRevision = receipt.observedRevision

def ArtifactIdentityBound (receipt : ArtifactReceipt) : Prop :=
  PresenceCheckPassed receipt ∧ DigestBound receipt ∧
  FormatBound receipt ∧ RevisionBound receipt

instance (receipt : ArtifactReceipt) : Decidable (PresenceCheckPassed receipt) := by
  unfold PresenceCheckPassed
  infer_instance

instance (receipt : ArtifactReceipt) : Decidable (DigestBound receipt) := by
  unfold DigestBound
  infer_instance

instance (receipt : ArtifactReceipt) : Decidable (FormatBound receipt) := by
  unfold FormatBound
  infer_instance

instance (receipt : ArtifactReceipt) : Decidable (RevisionBound receipt) := by
  unfold RevisionBound
  infer_instance

instance (receipt : ArtifactReceipt) : Decidable (ArtifactIdentityBound receipt) := by
  unfold ArtifactIdentityBound
  infer_instance

/-- Presence and non-emptiness can coexist with a stale digest and revision. -/
theorem presence_does_not_establish_identity :
    ∃ receipt : ArtifactReceipt,
      PresenceCheckPassed receipt ∧ ¬ ArtifactIdentityBound receipt := by
  exact ⟨⟨true, 1, "old", "new", "AP242", "AP242", "r1", "r2"⟩,
    by decide, by decide⟩

/-- Even a matching payload digest does not establish the declared format. -/
theorem matching_digest_does_not_establish_format :
    ∃ receipt : ArtifactReceipt,
      DigestBound receipt ∧ ¬ FormatBound receipt := by
  exact ⟨⟨true, 1, "same", "same", "AP242", "AP214", "r", "r"⟩,
    by decide, by decide⟩

/-- Equal blank fields are not treated as bindings. -/
theorem blank_fields_do_not_bind :
    ¬ ArtifactIdentityBound ⟨true, 1, "", "", "", "", "", ""⟩ := by
  decide

/-- A completely matching supplied record satisfies this narrow predicate. -/
theorem full_supplied_binding_can_pass :
    ArtifactIdentityBound
      ⟨true, 148996, "digest", "digest", "AP242", "AP242", "rev", "rev"⟩ := by
  decide

theorem identity_binding_requires_format {receipt : ArtifactReceipt}
    (bound : ArtifactIdentityBound receipt) : FormatBound receipt :=
  bound.2.2.1

#print axioms presence_does_not_establish_identity
#print axioms matching_digest_does_not_establish_format
#print axioms blank_fields_do_not_bind
#print axioms full_supplied_binding_can_pass
#print axioms identity_binding_requires_format

end Eosphorus.ArtifactBinding
