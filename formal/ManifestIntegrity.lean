namespace Eosphorus.ManifestIntegrity

/-- Supplied observations at one required manifest key.  SHA computation and
syntax checking are external premises; equality compares digest labels. -/
structure Row where
  uniqueDeclaration : Bool
  validDigestShape : Bool
  expected : Option String
  observed : Option String
deriving DecidableEq, Repr

def ShapePassed (r : Row) : Prop :=
  r.validDigestShape = true ∧ r.observed ≠ none

def HashMatched (r : Row) : Prop :=
  r.uniqueDeclaration = true ∧ ShapePassed r ∧
  r.expected ≠ none ∧ r.expected = r.observed

instance (r : Row) : Decidable (ShapePassed r) := by
  unfold ShapePassed
  infer_instance

instance (r : Row) : Decidable (HashMatched r) := by
  unfold HashMatched
  infer_instance

theorem match_requires_shape {r : Row} (h : HashMatched r) :
    ShapePassed r := h.2.1

theorem match_requires_declared_digest {r : Row} (h : HashMatched r) :
    r.expected ≠ none := h.2.2.1

theorem shape_not_match :
    ∃ r : Row, ShapePassed r ∧ ¬ HashMatched r := by
  exact ⟨⟨true, true, some "declared", some "different"⟩, by decide, by decide⟩

theorem matching_labels_without_unique_declaration_not_match :
    ¬ HashMatched ⟨false, true, some "same", some "same"⟩ := by decide

theorem missing_payload_not_match :
    ¬ HashMatched ⟨true, true, some "declared", none⟩ := by decide

/-- Completeness is scoped to a stipulated roster, not inferred from matches. -/
def Complete (required : α → Prop) (rows : α → Row) : Prop :=
  ∀ k, required k → HashMatched (rows k)

theorem complete_supplies_match {required : α → Prop} {rows : α → Row}
    (h : Complete required rows) {k : α} (hk : required k) :
    HashMatched (rows k) := h k hk

theorem missing_required_blocks_complete {required : α → Prop} {rows : α → Row}
    {k : α} (hk : required k) (missing : (rows k).observed = none) :
    ¬ Complete required rows := by
  intro h
  exact (match_requires_shape (h k hk)).2 missing

#print axioms match_requires_shape
#print axioms match_requires_declared_digest
#print axioms shape_not_match
#print axioms matching_labels_without_unique_declaration_not_match
#print axioms missing_payload_not_match
#print axioms complete_supplies_match
#print axioms missing_required_blocks_complete

end Eosphorus.ManifestIntegrity
