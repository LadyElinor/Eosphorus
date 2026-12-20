import Std

namespace Eosphorus.EvidenceClassCoverage

/-- Supplied qualifying evidence relation, not a semantic warrant. -/
def mixed (entities kinds : List Nat) (cell : Nat → Nat → Prop) : Prop :=
  ∀ e ∈ entities, ∃ k ∈ kinds, cell e k

def uniform (entities kinds : List Nat) (cell : Nat → Nat → Prop) : Prop :=
  ∃ k ∈ kinds, ∀ e ∈ entities, cell e k

theorem uniform_implies_mixed (entities kinds : List Nat)
    (cell : Nat → Nat → Prop) (h : uniform entities kinds cell) :
    mixed entities kinds cell := by
  obtain ⟨k, hk, all⟩ := h
  intro e he
  exact ⟨k, hk, all e he⟩

/-- The two finite registers have equal represented entity lists and
    equal numbers of distinct cells, but only one has a common class. -/
def roster : List Nat := [0, 1]
def dated : List (Nat × Nat) := [(0, 0), (1, 0)]
def heterogeneous : List (Nat × Nat) := [(0, 0), (1, 1)]

def represented (cells : List (Nat × Nat)) : List Nat :=
  (cells.map Prod.fst).eraseDups

theorem same_presence_and_count :
    represented dated = represented heterogeneous ∧
    dated.length = heterogeneous.length := by decide

theorem mixed_without_uniform :
    mixed roster roster (fun e k => (e, k) ∈ heterogeneous) ∧
    ¬ uniform roster roster (fun e k => (e, k) ∈ heterogeneous) := by
  constructor
  · intro e he
    simp [roster] at he
    rcases he with h | h
    · subst e
      exact ⟨0, by simp [roster], by simp [heterogeneous]⟩
    · subst e
      exact ⟨1, by simp [roster], by simp [heterogeneous]⟩
  · intro h
    obtain ⟨k, hk, all⟩ := h
    simp [roster] at hk
    rcases hk with h | h
    · subst k
      have bad := all 1 (by simp [roster])
      simp [heterogeneous] at bad
    · subst k
      have bad := all 0 (by simp [roster])
      simp [heterogeneous] at bad

theorem dated_uniform :
    uniform roster roster (fun e k => (e, k) ∈ dated) := by
  refine ⟨0, by simp [roster], ?_⟩
  intro e he
  simp [roster] at he
  rcases he with h | h
  · subst e
    simp [dated]
  · subst e
    simp [dated]

/-- No classifier using only represented identities and number of cells
    can give both results correctly on these two registers. -/
theorem no_summary_classifier (f : List Nat → Nat → Bool) :
    ¬ (f (represented dated) dated.length = true ∧
       f (represented heterogeneous) heterogeneous.length = false) := by
  intro h
  have eq := same_presence_and_count
  have bad := h.2
  have same : f (represented dated) dated.length =
      f (represented heterogeneous) heterogeneous.length :=
    by rw [eq.1, eq.2]
  have impossible : true = false := h.1.symm.trans (same.trans bad)
  nomatch impossible

#print axioms uniform_implies_mixed
#print axioms same_presence_and_count
#print axioms mixed_without_uniform
#print axioms dated_uniform
#print axioms no_summary_classifier

end Eosphorus.EvidenceClassCoverage
