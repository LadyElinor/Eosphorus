import Std

namespace Eosphorus.NetMovement

/-- Comparable signed movements in one stipulated, complete, deduplicated
    ledger. Added and released magnitudes are nonnegative; neither describes
    cash receipt or legal entitlement without separate evidence. -/
structure Movement where
  added : Nat
  released : Nat
  deriving DecidableEq, Repr

def net (m : Movement) : Int :=
  (m.added : Int) - (m.released : Int)

def gross (m : Movement) : Nat := m.added + m.released

def widen (m : Movement) (k : Nat) : Movement :=
  ⟨m.added + k, m.released + k⟩

theorem common_offset_preserves_net (m : Movement) (k : Nat) :
    net (widen m k) = net m := by
  simp [net, widen] <;> omega

theorem common_offset_increases_gross (m : Movement) (k : Nat) :
    gross (widen m k) = gross m + 2 * k := by
  simp [gross, widen] <;> omega

theorem zero_gross_iff (m : Movement) :
    gross m = 0 ↔ m.added = 0 ∧ m.released = 0 := by
  simp [gross] <;> omega

theorem balanced_zero_net (k : Nat) : net ⟨k, k⟩ = 0 := by
  simp [net]

theorem zero_net_unbounded_gross (b : Nat) :
    ∃ m : Movement, net m = 0 ∧ b < gross m := by
  refine ⟨⟨b+1, b+1⟩, balanced_zero_net (b+1), ?_⟩
  simp [gross] <;> omega

theorem no_net_only_gross_classifier (f : Int → Bool)
    (h : ∀ m : Movement, f (net m) = decide (gross m = 0)) : False := by
  have a : f 0 = true := by simpa [net, gross] using h ⟨0, 0⟩
  have b : f 0 = false := by simpa [net, gross] using h ⟨1, 1⟩
  exact Bool.noConfusion (a.symm.trans b)

-- Same complete aggregate, different named recipients' net positions.
def combine (a b : Movement) : Movement :=
  ⟨a.added + b.added, a.released + b.released⟩

theorem combine_commutes (a b : Movement) : combine a b = combine b a := by
  simp [combine, Nat.add_comm]

theorem same_aggregate_different_recipient :
    ∃ a b : Movement, combine a b = combine b a ∧ net a ≠ net b := by
  exact ⟨⟨1, 0⟩, ⟨0, 1⟩, combine_commutes _ _, by decide⟩

#print axioms common_offset_preserves_net
#print axioms common_offset_increases_gross
#print axioms zero_gross_iff
#print axioms balanced_zero_net
#print axioms zero_net_unbounded_gross
#print axioms no_net_only_gross_classifier
#print axioms combine_commutes
#print axioms same_aggregate_different_recipient

end Eosphorus.NetMovement
