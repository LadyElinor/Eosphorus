# Responsible urgency: reform, bounded waiting and preservation

[Book III, chapter XXVII](../book/III/27-the-price-of-haste.md) ·
[Lean](ReformReview.lean) · [Examples](ReformReviewCases.lean) ·
[Python screen](../reform_review.py) · [Tests](../tests/test_reform_review.py)

Three independent, advisory screens for one specified ordinary irreversible
reform, one ordinary delay and a separate temporary preservation proposal:

| Screen | Required supplied findings and clock |
| --- | --- |
| Ordinary act | Authority, examination of decisive premises, supported service continuity through transition, now ≤ lastStart. |
| Bounded wait | Justified delay within mandate, supported interim service, now < nextReview, positive review duration, nextReview + duration ≤ lastStart. |
| Temporary preservation | Its own positive warrant and feasible bounded route. |

A finding is true, false or unresolved (None). Only affirmative findings
pass. The last useful start is stipulated from the actual service and
decision calendar; a review finishes at nextReview + duration. At equality
it can still finish in time. The clock does not establish that the review
will in fact finish or that there will be no interruption. Reassess when
material facts change; do not restart the original deadline by renaming a
review. A preservation warrant must be specific to its act, scope,
authority, expiry and continuation conditions: the model consumes a
finding about these and does not implement them.

Seven named results concern the supplied model:
- A passing wait satisfies the three clock constraints. A review ending
  after the useful start cannot pass.
- Unknown assumptions and a failed continuity finding each block the
  ordinary act. Unknown preservation authority blocks the bridge.
- Meeting a stipulated floor in both consecutive service windows implies
  the combined total meets twice the floor. The converse fails: one plus
  one and zero plus two have equal totals but opposite continuity.

The cases include both ordinary options passing, neither passing, a
separately warranted bridge when both fail, and unknown, failed and
boundary inputs. The Python exercise tests every assignment of seven
three-valued findings (2,187 assignments) at a fixed valid clock, 625
small clock tuples, 125 continuity triples, and explicit gate withdrawal
and invalid inputs. The tests and Lean propositions are related models;
no implementation-refinement theorem is claimed.

The screen is not a decision function, proof of actual service, measure
of justice, audit of a real contract, or grant of permission. It is
insufficient for emergency authorization, competing or recurring needs,
uncertain start dates, allocation of shared reviewers, or disputed
definitions of essential service. A failed screen says that a stated
route did not pass this review, not that its conduct is illegal or its
premises disproven. A passing one supplies no authority beyond what was
already stipulated. If all fail, seek competent escalation or another
lawful route and keep any residual duty open; do not invent an act.

Related results: [Urgency](URGENCY.md) (shared review windows),
[Dispatch](DISPATCH.md) (material change and stays), [Delay](DELAY.md)
(matched obligations), [Power](POWER.md) (routes, authority and remedy),
[HardshipScope](HardshipScope.lean) (distributed consequences),
[AuthorityHistory](AuthorityHistory.lean) (recorded authority over time)
and [RecusalScope](RecusalScope.lean) (practical stage control).

Run `python3 -m unittest discover -s tests -v` and
`bash formal/check.sh` with the repository's pinned Lean toolchain.
