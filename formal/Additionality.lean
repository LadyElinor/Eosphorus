import Std

namespace Eosphorus.Additionality

/-- Descriptive private funding and its unobserved alternative are
    different inputs. Signed arithmetic preserves displacement. -/
def effect (observed withoutProgram : Int) : Int :=
  observed - withoutProgram

theorem bounds (observed baseline low high : Int)
    (hlo : low ≤ baseline) (hhi : baseline ≤ high) :
    effect observed high ≤ effect observed baseline ∧
      effect observed baseline ≤ effect observed low := by
  unfold effect
  omega

theorem endpoint_exact (observed low high : Int) (h : low ≤ high) :
    (∃ b, low ≤ b ∧ b ≤ high ∧ effect observed b = effect observed high) ∧
    (∃ b, low ≤ b ∧ b ≤ high ∧ effect observed b = effect observed low) :=
  ⟨⟨high, h, by omega, rfl⟩, ⟨low, by omega, h, rfl⟩⟩

theorem positive_iff (observed baseline : Int) :
    0 < effect observed baseline ↔ baseline < observed := by
  unfold effect
  omega

theorem zero_iff (observed baseline : Int) :
    effect observed baseline = 0 ↔ baseline = observed := by
  unfold effect
  omega

theorem negative_iff (observed baseline : Int) :
    effect observed baseline < 0 ↔ observed < baseline := by
  unfold effect
  omega

/-- The same observed private amount paired with the same public
    payment admits positive, zero and negative effects. -/
theorem same_observed_different_effect :
    effect 100 0 = 100 ∧ effect 100 100 = 0 ∧ effect 100 130 = -30 := by
  decide

#print axioms bounds
#print axioms endpoint_exact
#print axioms positive_iff
#print axioms zero_iff
#print axioms negative_iff
#print axioms same_observed_different_effect
end Eosphorus.Additionality
