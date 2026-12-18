# Ordered scores and decision thresholds

`ScoreBoundary.lean` compares two supplied integer-valued functions on the
same population. `SameOrder` checks every pair, including ties;
`SameThreshold` checks every member at one inclusive threshold. Neither is
an empirical calibration claim or a warrant for the threshold.

| Declaration | Meaning |
| --- | --- |
| `translation_preserves_order` | Adding the same integer to every score preserves every weak-order comparison. |
| `shift_threshold_with_score` | Translating the threshold by the same amount preserves eligibility. It need not be legitimate to change a threshold. |
| `all_thresholds_fix_scores` | If the two systems agree at every integer threshold for every member, their supplied integer scores agree pointwise. |
| `same_order_opposite_eligibility` | Scores 82 and 76 versus 72 and 66 preserve order, but change eligibility at 80. |

The examples also distinguish agreement at one threshold from score equality,
and a tie from an ordered pair. `score_boundary.py` requires a matched nonempty
population and explicitly compares the three notions. No result verifies an
unseen candidate population, the source of a score, a real calibration or the
value and authority of a decision rule. The general lesson applies to any
rank-only regression, not just vector search.

The scope extension distinguishes output containment in an effective selection
from containment in the intended authorization. `scope_transfer` needs both
output-to-effective and effective-to-intended containment;
`unfiltered_fallback_counterexample` exhibits output admitted by an unrestricted
effective selection but forbidden by the intended one. It does not establish
that any concrete caller's policy is legitimate or that any source disclosed
restricted records.
