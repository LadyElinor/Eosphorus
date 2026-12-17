namespace Eosphorus.ContractLineage

/-- A small receipt model with separate archive and payload identities.  The
numbers stand for already supplied identifiers; no hash property is assumed. -/
structure Receipt where
  contractVersion : Nat
  archiveDigest : Nat
  payloadDigest : Nat
  verifiedBy : Nat
  retained : Bool
deriving DecidableEq, Repr

/-- Current acceptance is indexed by the exact current contract and archive. -/
def CurrentAccepts (expectedVersion expectedArchive : Nat)
    (receipt : Receipt) : Prop :=
  receipt.contractVersion = expectedVersion ∧
  receipt.verifiedBy = expectedVersion ∧
  receipt.archiveDigest = expectedArchive ∧
  receipt.payloadDigest ≠ 0

/-- Historical review requires retention and a decoder for the receipt's own
contract.  It does not make the decoded claim true. -/
def HistoricallyReviewable (decoders : List Nat) (receipt : Receipt) : Prop :=
  receipt.retained = true ∧
  receipt.contractVersion ∈ decoders ∧
  receipt.verifiedBy = receipt.contractVersion ∧
  receipt.archiveDigest ≠ 0 ∧
  receipt.payloadDigest ≠ 0

theorem current_acceptance_requires_exact_version
    {version archive : Nat} {receipt : Receipt}
    (accepted : CurrentAccepts version archive receipt) :
    receipt.contractVersion = version :=
  accepted.1

theorem current_acceptance_requires_matching_verifier
    {version archive : Nat} {receipt : Receipt}
    (accepted : CurrentAccepts version archive receipt) :
    receipt.verifiedBy = version :=
  accepted.2.1

theorem historical_review_requires_retention
    {decoders : List Nat} {receipt : Receipt}
    (reviewable : HistoricallyReviewable decoders receipt) :
    receipt.retained = true :=
  reviewable.1

/-- Equal payloads can inhabit byte-distinct archives. -/
theorem same_payload_does_not_identify_archive :
    ∃ first second : Receipt,
      first.payloadDigest = second.payloadDigest ∧
      first.archiveDigest ≠ second.archiveDigest := by
  exact ⟨⟨1, 11, 7, 1, true⟩, ⟨2, 22, 7, 2, true⟩, rfl, by decide⟩

/-- A retained v1 record can remain readable under v1 while failing an exact
v2 current-acceptance gate. -/
theorem legacy_can_be_historical_without_being_current :
    ∃ receipt : Receipt,
      HistoricallyReviewable [1] receipt ∧
      ¬ CurrentAccepts 2 22 receipt := by
  refine ⟨⟨1, 11, 7, 1, true⟩, ?_, ?_⟩
  · simp [HistoricallyReviewable]
  · simp [CurrentAccepts]

/-- Merely changing the contract label cannot promote verification performed
under an older contract. -/
theorem relabelled_legacy_is_not_current :
    ¬ CurrentAccepts 2 22 ⟨2, 22, 7, 1, true⟩ := by
  simp [CurrentAccepts]

theorem exact_current_receipt_is_accepted :
    CurrentAccepts 2 22 ⟨2, 22, 7, 2, true⟩ := by
  simp [CurrentAccepts]

#print axioms current_acceptance_requires_exact_version
#print axioms current_acceptance_requires_matching_verifier
#print axioms historical_review_requires_retention
#print axioms same_payload_does_not_identify_archive
#print axioms legacy_can_be_historical_without_being_current
#print axioms relabelled_legacy_is_not_current
#print axioms exact_current_receipt_is_accepted

end Eosphorus.ContractLineage

