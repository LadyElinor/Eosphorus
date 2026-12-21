namespace Eosphorus.RetrievalReceipt

inductive Route where
  | direct | redirect | mirror | related | unknown
  deriving DecidableEq

structure Receipt (Target : Type) where
  requested : Target
  returned : Option Target
  route : Route
  identityChecked : Bool
  fullBody : Bool

def TargetReviewed (r : Receipt α) : Prop :=
  (r.route = .direct ∨ r.route = .redirect ∨ r.route = .mirror) ∧
  r.returned = some r.requested ∧ r.identityChecked = true ∧ r.fullBody = true

theorem reviewed_requires_identity {r : Receipt α} (h : TargetReviewed r) :
    r.returned = some r.requested ∧ r.identityChecked = true :=
  ⟨h.2.1, h.2.2.1⟩

theorem reviewed_requires_full_body {r : Receipt α} (h : TargetReviewed r) :
    r.fullBody = true := h.2.2.2

theorem wrong_target_blocks {r : Receipt α}
    (h : r.returned ≠ some r.requested) : ¬ TargetReviewed r :=
  fun reviewed => h reviewed.2.1

theorem unchecked_blocks {r : Receipt α}
    (h : r.identityChecked = false) : ¬ TargetReviewed r := by
  intro reviewed
  have bad : false = true := h.symm.trans reviewed.2.2.1
  cases bad

theorem partial_blocks {r : Receipt α} (h : r.fullBody = false) :
    ¬ TargetReviewed r := by
  intro reviewed
  have bad : false = true := h.symm.trans reviewed.2.2.2
  cases bad

theorem related_blocks {r : Receipt α} (h : r.route = .related) :
    ¬ TargetReviewed r := by
  intro reviewed
  rcases reviewed.1 with direct | redirect | mirror
  · cases h.symm.trans direct
  · cases h.symm.trans redirect
  · cases h.symm.trans mirror

theorem bound_mirror_reviews {k : α} :
    TargetReviewed (⟨k, some k, .mirror, true, true⟩ : Receipt α) :=
  ⟨Or.inr (Or.inr rfl), rfl, rfl, rfl⟩

#print axioms reviewed_requires_identity
#print axioms reviewed_requires_full_body
#print axioms wrong_target_blocks
#print axioms unchecked_blocks
#print axioms partial_blocks
#print axioms related_blocks
#print axioms bound_mirror_reviews

end Eosphorus.RetrievalReceipt
