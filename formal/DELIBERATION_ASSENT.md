# DELIBERATION-001 · Whose conclusion is it?

[Lean](DeliberationAssent.lean) · [Python](../deliberation_assent.py) · [tests](../tests/test_deliberation_assent.py)

Fix a matter, exact revision, and inclusive final-response window.
A checked roster names the people whose *documented unanimous support*
is being claimed. That roster is nonempty; its checked inventory names
only current explicit final responses. Every supplied response must be
verified, in scope, from a roster member and in support; each roster
member must have a response. Duplicate agreeing rows do not substitute
for a missing person. Contradictory, disputed or out-of-scope rows
presented as current defeat this strict check.

| Result | Meaning |
|---|---|
| `valid_support_scope` | The matched final response has exactly the required properties. |
| `unanimous_response_scope` | Every supplied current final response matches. |
| `unanimous_covers_roster` | Every required person has a final supporting response. |
| `contrary_final_response_blocks` | A contrary supplied current response defeats unanimity. |
| `unchecked_or_empty_never_unanimous` | Neither uncertainty about completeness nor a vacuous roster suffices. |
| `same_summary_different_unanimity` | Equal initial readings and recorder conclusions can conceal silence or dissent. |
| `no_first_reading_classifier` | No classifier of the first-reading summary and recorder conclusion alone can distinguish the complete and silent examples. |
| `stale_or_conflicted` | A superseded revision, out-of-window response or unresolved contradictory row fails. |

This is not a requirement that all decisions be unanimous. A lawful
majority, delegated action, emergency decision or reasoned compromise
may proceed without agreement. It is a rule for attributing one
particular kind of agreement. A dissenting person's recorded view may
change; a verified supersession must be established separately rather
than deleting its history. Keep original and superseding receipts apart
from the set of current responses. Silence is neither a supporting
response nor evidence of opposition. A dissent record is not evidence
of wrongful obstruction.

The model does not infer free consent, authenticity, roster legitimacy,
truth, correctness, authority, or actual human independence; the
verification and completeness flags are supplied judgments. It does
not resolve competing time stamps or infer private beliefs. The
exhaustive Python test checks a finite domain, not a proof of refinement.
See [the invented case](../cases/deliberation-assent.md), [Council](COUNCIL.md)
and [package votes](PACKAGE_VOTE.md).
