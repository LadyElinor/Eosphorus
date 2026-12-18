import PublicCriterion

namespace Eosphorus.PublicCriterionCases

open Eosphorus.PublicCriterion

example : fitsPool fixtureAllocation = true := by decide
example : fitsPool alternativeAllocation = true := by decide
example : fixtureScore fixtureAllocation = true := by decide
example : fixtureScore alternativeAllocation = false := by decide

example : ¬ ScoreDeterminedBy fitsPool fixtureScore := by
  exact undisclosed_fixture_not_determined_by_pool_fit

example : ScoreDeterminedBy fitsPool (fun allocation => fitsPool allocation) := by
  exact score_composed_with_public_view_is_determined fitsPool (fun result => result)

end Eosphorus.PublicCriterionCases
