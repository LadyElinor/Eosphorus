# Agreement is not a reference

`Review.lean` proves two small boundaries about evaluation.

- `agreement_does_not_establish_soundness` constructs two evaluators that agree on every item and share the same error. Agreement supplies no premise connecting a label to truth.
- `three_of_four_correct` and `single_person_uncovered` use four occurrences belonging to two people. Three occurrences are correct, yet the person represented once has no correct occurrence.

The eight examples in `ReviewCases.lean` check the concrete ownership and coverage assignments. These results do not show that agreement is useless or that aggregate scores should be discarded. They show what those observations cannot establish without an independently warranted reference and a denominator fitted to the question.

The model reduces judgments and correctness to Booleans. It does not represent graded relevance, abstention, annotator competence, correlated training, historical truth or the cost of an error. A real review should preserve those fields rather than reading them into these theorems.
