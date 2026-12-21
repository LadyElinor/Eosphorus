namespace Eosphorus.CollectiveAttribution

/-- Two stipulated roster members' personal performance of one act.
The collective action itself is established separately. -/
structure World where
  first : Bool
  second : Bool
  deriving DecidableEq

/-- An independent premise may require at least one listed member to have
personally performed the act. A closed roster alone does not establish it. -/
def compatible (memberRequired : Bool) (w : World) : Bool :=
  !memberRequired || w.first || w.second

theorem same_collective_act_different_actor :
    compatible true ⟨true, false⟩ = true ∧
    compatible true ⟨false, true⟩ = true := by decide

theorem both_may_perform : compatible true ⟨true, true⟩ = true := by decide

theorem no_performer_without_member_requirement :
    compatible false ⟨false, false⟩ = true := by decide

theorem no_performer_conflicts_with_requirement :
    compatible true ⟨false, false⟩ = false := by decide

theorem last_member_required (w : World)
    (h : compatible true w = true) (excluded : w.first = false) :
    w.second = true := by
  simpa [compatible, excluded] using h

theorem first_performer_does_not_exclude_second :
    compatible true ⟨true, false⟩ = true ∧
    compatible true ⟨true, true⟩ = true := by decide

/-- No classifier using only required membership-performance as input
can identify the first actor in all compatible worlds. -/
theorem no_group_only_classifier (f : Bool → Bool)
    (h : ∀ w : World, compatible true w = true → f true = w.first) :
    False := by
  have p := h ⟨true, false⟩ (by decide)
  have q := h ⟨false, true⟩ (by decide)
  have bad : true = false := p.symm.trans q
  cases bad

#print axioms same_collective_act_different_actor
#print axioms both_may_perform
#print axioms no_performer_without_member_requirement
#print axioms no_performer_conflicts_with_requirement
#print axioms last_member_required
#print axioms first_performer_does_not_exclude_second
#print axioms no_group_only_classifier

end Eosphorus.CollectiveAttribution
