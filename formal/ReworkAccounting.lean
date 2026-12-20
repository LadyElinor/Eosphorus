import Std

namespace Eosphorus.ReworkAccounting

/-- A list of nonnegative counts in the order of an externally supplied roster. -/
def withinCap (cap : Nat) (counts : List Nat) : Bool :=
  counts.all (fun n => decide (n ≤ cap))

def concentrated : List Nat := [4, 1, 1]
def distributed : List Nat := [2, 2, 2]

theorem same_total_different_cap :
    concentrated.length = distributed.length ∧
    concentrated.sum = distributed.sum ∧
    withinCap 3 concentrated = false ∧
    withinCap 3 distributed = true := by decide

/-- Rosters of the same size and with the same total are not enough. -/
theorem no_summary_classifier
    (classify : Nat → Nat → Bool)
    (hc : classify concentrated.length concentrated.sum = withinCap 3 concentrated)
    (hd : classify distributed.length distributed.sum = withinCap 3 distributed) :
    False := by
  have hc' : classify 3 6 = false := hc
  have hd' : classify 3 6 = true := hd
  rw [hc'] at hd'
  cases hd'

/-- A bound on every entry implies an aggregate bound; not conversely. -/
theorem bounded_sum (counts : List Nat) (cap : Nat)
    (h : ∀ n ∈ counts, n ≤ cap) : counts.sum ≤ counts.length * cap := by
  induction counts with
  | nil => simp
  | cons x xs ih =>
    have hx : x ≤ cap := h x (by simp)
    have ht : ∀ n ∈ xs, n ≤ cap := by
      intro n hn
      exact h n (by simp [hn])
    have hs := ih ht
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem aggregate_bound_not_sufficient :
    concentrated.sum ≤ concentrated.length * 3 ∧
    withinCap 3 concentrated = false := by decide

#print axioms same_total_different_cap
#print axioms no_summary_classifier
#print axioms bounded_sum
#print axioms aggregate_bound_not_sufficient

end Eosphorus.ReworkAccounting
