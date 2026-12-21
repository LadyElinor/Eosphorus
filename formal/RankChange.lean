namespace Eosphorus.RankChange

/-- Competition rank on an explicitly supplied peer-score list.
Higher scores are ranked first; ties are not broken arbitrarily. -/
def rank (focal : Nat) (peers : List Nat) : Nat :=
  (peers.filter fun other => decide (focal < other)).length + 1

theorem rank_positive (focal : Nat) (peers : List Nat) :
    0 < rank focal peers := by
  unfold rank
  exact Nat.zero_lt_succ _

theorem alone_rank_one (focal : Nat) : rank focal [] = 1 := rfl

theorem ties_rank_one : rank 5 [5, 5] = 1 := by decide

/-- Same two-person cohort, favorable ordinal change, declining score. -/
theorem rise_with_lower_score :
    rank 7 [6] < rank 8 [9] ∧ 7 < (8 : Nat) := by decide

/-- No score change is necessary when a superior peer leaves the roster. -/
theorem roster_departure_counterexample :
    rank 5 [] < rank 5 [8] := by decide

/-- A fixed ordinal position is consistent with a lower score. -/
theorem fixed_rank_lower_score :
    rank 3 [1] = rank 6 [1] ∧ 3 < (6 : Nat) := by decide

theorem higher_score_worse_rank :
    rank 7 [9] > rank 6 [5] ∧ 6 < (7 : Nat) := by decide

#print axioms rank_positive
#print axioms alone_rank_one
#print axioms ties_rank_one
#print axioms rise_with_lower_score
#print axioms roster_departure_counterexample
#print axioms fixed_rank_lower_score
#print axioms higher_score_worse_rank

end Eosphorus.RankChange
