import Std

namespace Eosphorus.ReviewCapacity

/-- Two workers, two duties, one common window and commensurable work units.
    Eligibility is a supplied, verified qualification to perform a duty. -/
structure Allocation where
  x11 : Nat
  x12 : Nat
  x21 : Nat
  x22 : Nat

def fits (c1 c2 d1 d2 : Nat) (e11 e12 e21 e22 : Bool)
    (a : Allocation) : Prop :=
  a.x11 + a.x12 ≤ c1 ∧ a.x21 + a.x22 ≤ c2 ∧
  a.x11 + a.x21 = d1 ∧ a.x12 + a.x22 = d2 ∧
  (e11 = false → a.x11 = 0) ∧ (e12 = false → a.x12 = 0) ∧
  (e21 = false → a.x21 = 0) ∧ (e22 = false → a.x22 = 0)

theorem total_bound (c1 c2 d1 d2 : Nat) (e11 e12 e21 e22 : Bool)
    (a : Allocation) (h : fits c1 c2 d1 d2 e11 e12 e21 e22 a) :
    d1 + d2 ≤ c1 + c2 := by
  rcases h with ⟨h1,h2,h3,h4,_,_,_,_⟩
  omega

theorem shared_worker_bound (c1 c2 d1 d2 : Nat) (a : Allocation)
    (h : fits c1 c2 d1 d2 true true false false a) :
    d1 + d2 ≤ c1 := by
  rcases h with ⟨h1,_,h3,h4,_,_,h7,h8⟩
  have z1 := h7 rfl
  have z2 := h8 rfl
  omega

theorem shared_worker_suffices (c1 c2 d1 d2 : Nat) (h : d1 + d2 ≤ c1) :
    ∃ a, fits c1 c2 d1 d2 true true false false a := by
  exact ⟨⟨d1,d2,0,0⟩, by simp [fits, h]⟩

theorem separate_workers_suffice (c1 c2 d1 d2 : Nat)
    (h1 : d1 ≤ c1) (h2 : d2 ≤ c2) :
    ∃ a, fits c1 c2 d1 d2 true false false true a := by
  exact ⟨⟨d1,0,0,d2⟩, by simp [fits, h1, h2]⟩

/-- Both duties are separately feasible, but no allocation meets both.
    The very same capacities and demands permit joint review with a
    different eligibility matrix. -/
theorem same_budget_different_feasibility :
    (∃ a, fits 1 1 1 0 true true false false a) ∧
    (∃ a, fits 1 1 0 1 true true false false a) ∧
    (¬ ∃ a, fits 1 1 1 1 true true false false a) ∧
    (∃ a, fits 1 1 1 1 true false false true a) := by
  refine ⟨shared_worker_suffices 1 1 1 0 (by decide),
    shared_worker_suffices 1 1 0 1 (by decide), ?_,
    separate_workers_suffice 1 1 1 1 (by decide) (by decide)⟩
  rintro ⟨a,h⟩
  have impossible := shared_worker_bound 1 1 1 1 a h
  omega

theorem budget_not_classifier (f : Nat → Nat → Nat → Nat → Bool)
    (h1 : f 1 1 1 1 = true ↔ ∃ a, fits 1 1 1 1 true true false false a)
    (h2 : f 1 1 1 1 = true ↔ ∃ a, fits 1 1 1 1 true false false true a) :
    False := by
  exact same_budget_different_feasibility.2.2.1
    (h1.mp (h2.mpr same_budget_different_feasibility.2.2.2))

#print axioms total_bound
#print axioms shared_worker_bound
#print axioms shared_worker_suffices
#print axioms separate_workers_suffice
#print axioms same_budget_different_feasibility
#print axioms budget_not_classifier

end Eosphorus.ReviewCapacity
