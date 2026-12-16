set_option autoImplicit false
namespace Eosphorus.Urgency

/-- Both requests are ready at minute zero. Cutoff is inclusive. -/
structure Request where
  minutes : Nat
  cutoff : Nat

def alone (a : Request) : Prop := a.minutes ≤ a.cutoff

def schedule (a b : Request) (s t : Nat) : Prop :=
  s + a.minutes ≤ a.cutoff ∧ t + b.minutes ≤ b.cutoff ∧
  (s + a.minutes ≤ t ∨ t + b.minutes ≤ s)

def feasible (a b : Request) : Prop := ∃ s t, schedule a b s t

theorem separate_checks (a b : Request) (h : feasible a b) :
    alone a ∧ alone b := by
  obtain ⟨s, t, ha, hb, _⟩ := h
  unfold alone
  omega

/-- Arbitrary idle time and either ordering are allowed on the left. -/
theorem earlier_first (a b : Request) (order : a.cutoff ≤ b.cutoff) :
    feasible a b ↔ schedule a b 0 a.minutes := by
  constructor
  · rintro ⟨s, t, ha, hb, disjoint⟩
    unfold schedule
    omega
  · exact fun h => ⟨0, a.minutes, h⟩

theorem exact_test (a b : Request) (order : a.cutoff ≤ b.cutoff) :
    feasible a b ↔ alone a ∧ a.minutes + b.minutes ≤ b.cutoff := by
  rw [earlier_first a b order]
  unfold schedule alone
  omega

/-- Extending the later hold alone cannot cure a missed earlier cutoff. -/
theorem first_miss (a b : Request) (late : a.cutoff < a.minutes) :
    ¬ feasible a b := by
  intro h
  exact Nat.not_le_of_lt late (separate_checks a b h).1

end Eosphorus.Urgency
#print axioms Eosphorus.Urgency.separate_checks
#print axioms Eosphorus.Urgency.earlier_first
#print axioms Eosphorus.Urgency.exact_test
#print axioms Eosphorus.Urgency.first_miss
