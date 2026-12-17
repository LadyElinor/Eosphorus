# Agreement is not a reference

`Review.lean` proves two small boundaries about evaluation.

- `agreement_does_not_establish_soundness` constructs two evaluators that agree on every item and share the same error. Agreement supplies no premise connecting a label to truth.
- `three_of_four_correct` and `single_person_uncovered` use four occurrences belonging to two people. Three occurrences are correct, yet the person represented once has no correct occurrence.
- `same_evidence_different_policy` holds one record fixed. Reading every entered side returns conflict; allowing a specific entry to override the ordinary entries returns a positive verdict. The policy changes, not the evidence.
- `deletion_can_perfect_selected_score` removes the only failed item. The selected score becomes three out of three while the original remains three out of four.

The thirteen examples in `ReviewCases.lean` check the concrete ownership, coverage, policy and denominator assignments. These results do not show that agreement is useless or that aggregate scores should be discarded. They show what those observations cannot establish without an independently warranted reference, a declared readout policy and a denominator fitted to the question.

The model reduces judgments and correctness to Booleans and gives the specific-entry policy rather than defending it. It does not represent graded relevance, abstention, annotator competence, correlated training, historical truth or the cost of an error. A real review should preserve those fields rather than reading them into these theorems.
