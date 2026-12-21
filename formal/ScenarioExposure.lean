import Std

namespace Eosphorus.ScenarioExposure

/-- Separate upper bounds imply an upper bound on the joint sum
    in any one scenario. No claim that this sum can be attained. -/
theorem joint_bound (a b A B : Nat) (ha : a ≤ A) (hb : b ≤ B) :
    a + b ≤ A + B := by omega

/-- Equality requires attaining both bounds in the same scenario. -/
theorem joint_eq_iff (a b A B : Nat) (ha : a ≤ A) (hb : b ≤ B) :
    a + b = A + B ↔ a = A ∧ b = B := by
  constructor
  · intro h
    exact ⟨by omega, by omega⟩
  · rintro ⟨ea, eb⟩
    rw [ea, eb]

/-- Pointwise bounds over a supplied domain, not an inferred real-world
    scenario universe. -/
theorem attainable_iff {S : Type} (admitted : S → Prop)
    (a b : S → Nat) (A B : Nat)
    (ha : ∀ s, admitted s → a s ≤ A)
    (hb : ∀ s, admitted s → b s ≤ B) :
    (∃ s, admitted s ∧ a s + b s = A + B) ↔
    (∃ s, admitted s ∧ a s = A ∧ b s = B) := by
  constructor
  · rintro ⟨s, hs, eq⟩
    exact ⟨s, hs, (joint_eq_iff _ _ _ _ (ha s hs) (hb s hs)).mp eq⟩
  · rintro ⟨s, hs, ea, eb⟩
    exact ⟨s, hs, by rw [ea, eb]⟩

/-- In the absence of a simultaneous witness every admitted
    scenario falls strictly below the sum of the bounds. -/
theorem no_joint_peak {S : Type} (admitted : S → Prop) (a b : S → Nat)
    (A B : Nat)
    (ha : ∀ s, admitted s → a s ≤ A)
    (hb : ∀ s, admitted s → b s ≤ B)
    (hn : ¬ ∃ s, admitted s ∧ a s = A ∧ b s = B)
    (s : S) (hs : admitted s) : a s + b s < A + B := by
  have upper := joint_bound _ _ _ _ (ha s hs) (hb s hs)
  have neq : a s + b s ≠ A + B := by
    intro eq
    exact hn ⟨s, hs, (joint_eq_iff _ _ _ _ (ha s hs) (hb s hs)).mp eq⟩
  omega

def separatePeak (a b c d : Nat) := max a c + max b d
def jointPeak (a b c d : Nat) := max (a+b) (c+d)

/-- Two scenarios and two components suffice for non-identification. -/
theorem same_marginals_different_joint :
    max 60 0 = max 60 0 ∧ max 0 50 = max 50 0 ∧
    separatePeak 60 0 0 50 = separatePeak 60 50 0 0 ∧
    jointPeak 60 0 0 50 = 60 ∧ jointPeak 60 50 0 0 = 110 := by decide

/-- Adding a supplied feasible scenario can invalidate a claim
    that the old joint peak exhausted all possible totals. -/
theorem added_scenario_changes_joint :
    jointPeak 60 0 0 50 < 60 + 50 := by decide

#print axioms joint_bound
#print axioms joint_eq_iff
#print axioms attainable_iff
#print axioms no_joint_peak
#print axioms same_marginals_different_joint
#print axioms added_scenario_changes_joint
end Eosphorus.ScenarioExposure
