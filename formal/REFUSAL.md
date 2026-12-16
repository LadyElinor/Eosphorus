# Does refusal preserve what was owed?

[Reading](../cases/refusal.md) · [Lean](Refusal.lean) · [Twelve examples](RefusalCases.lean)

Fix one request and an independently established minimum of usable care. Compare a yes and a no to an optional invitation. The assessment may see the answer. The award rule receives only the assessed hours. Delivery may again depend on the answer. The model measures hours, leaving qualifications, continuity and the relief worker’s own rest to separate checks.

**Protected** means the minimum is met under both answers. This is a proposed necessary condition for the arrangement. It cannot establish that a person felt free or that incentives above the minimum are harmless.

| Policy | Offer after yes / no | Received after yes / no | Meets a four-hour minimum? |
| --- | --- | --- | --- |
| intact | 4 / 4 | 4 / 4 | Yes |
| downgrade | 4 / 0 | 4 / 0 | No |
| cancel | 4 / 4 | 4 / 0 | No |
| cutBoth | 2 / 2 | 2 / 2 | No |
| extra | 4 / 4 | 5 / 4 | Yes |

The final example tests the lower bound only. Investigate who paid for the extra hour and whether it put pressure on the recipient. With zero owed the test is vacuous. Establish entitlement independently of the answer.

## Four results

- `equal_assessments_equal_offers` identifies what the common award rule guarantees.
- `transfer_floor` carries an adequate yes result across to no under two sufficient assumptions. Assessment is unchanged and, at any fixed offer, refusal leaves at least as much usable service.
- `locate_shortfall` narrows the search. If yes meets the minimum and no falls short, the assessments differ or service under refusal is worse at the yes offer. Both may occur. Neither establishes motive.
- `offers_cannot_certify` rules out any universal decision procedure using both offers and the yes delivery alone. For positive need, intact and cancel give it identical inputs and require opposite answers.

This is a comparison of specified policies. No observation of one household reveals both potential outcomes. A mistaken entitlement, omitted channel of influence or shortage can change the interpretation. Run `bash formal/check.sh` from the repository root.
