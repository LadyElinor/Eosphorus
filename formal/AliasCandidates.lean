namespace Eosphorus.AliasCandidates

/-- The candidate predicate describes an exact-label query on a roster.
It is not an identity or authorization judgment. -/
def UniqueInRoster (candidates : α → Prop) (k : α) : Prop :=
  candidates k ∧ ∀ j, candidates j → j = k

def ScopedCandidate (candidates : α → Prop) (checked complete : Bool)
    (k : α) : Prop :=
  checked = true ∧ complete = true ∧ UniqueInRoster candidates k

theorem rival_blocks_unique {candidates : α → Prop} {a b k : α}
    (ha : candidates a) (hb : candidates b) (hne : a ≠ b) :
    ¬ UniqueInRoster candidates k := by
  intro h
  exact hne ((h.2 a ha).trans (h.2 b hb).symm)

theorem empty_blocks_unique {k : α} :
    ¬ UniqueInRoster (fun _ : α => False) k := by
  intro h
  exact h.1

theorem scoped_requires_observed_unique {candidates : α → Prop}
    {checked complete : Bool} {k : α}
    (h : ScopedCandidate candidates checked complete k) :
    UniqueInRoster candidates k := h.2.2

theorem unchecked_blocks_scoped {candidates : α → Prop} {complete : Bool}
    {k : α} : ¬ ScopedCandidate candidates false complete k := by
  intro h
  cases h.1

theorem incomplete_blocks_scoped {candidates : α → Prop} {checked : Bool}
    {k : α} : ¬ ScopedCandidate candidates checked false k := by
  intro h
  cases h.2.1

theorem sole_candidate_in_checked_scope {candidates : α → Prop} {k : α}
    (h : UniqueInRoster candidates k) :
    ScopedCandidate candidates true true k := ⟨rfl, rfl, h⟩

theorem adding_rival_blocks_scoped {candidates expanded : α → Prop}
    {a b k : α} {checked complete : Bool}
    (old : UniqueInRoster candidates a)
    (retained : ∀ j, candidates j → expanded j)
    (rival : expanded b) (distinct : a ≠ b) :
    ¬ ScopedCandidate expanded checked complete k := by
  intro h
  exact rival_blocks_unique (retained a old.1) rival distinct h.2.2

#print axioms rival_blocks_unique
#print axioms empty_blocks_unique
#print axioms scoped_requires_observed_unique
#print axioms unchecked_blocks_scoped
#print axioms incomplete_blocks_scoped
#print axioms sole_candidate_in_checked_scope
#print axioms adding_rival_blocks_scoped

end Eosphorus.AliasCandidates
