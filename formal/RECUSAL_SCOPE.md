# RECUSAL-001 · Changing the signature and changing the power

[Lean](RecusalScope.lean) · [Python](../recusal_scope.py) · [tests](../tests/test_recusal_scope.py)

One specific matter, decision revision and effective time window.
For a stipulated recusal rule, identify all required decisive stages
(such as criteria selection and approval), people barred from those
stages, and the checked stage inventory. Each record bears the stage,
actual signer, supplied effective controllers and a verification flag.
The controller list concerns operative authority, not mere association;
its completeness and classification are independent tasks. A verified
empty list is meaningful only if the independent assessment supports it.

| Result | Scope |
|---|---|
| `eligible_scope` | Admissible stage is required, checked, and has no barred signer or listed controller. |
| `cleared_scope` | Every recorded stage in a cleared inventory has those properties. |
| `cleared_covers_stage` | Every required stage has a recorded participant. |
| `known_barred_controller_blocks` | A known barred controller defeats clearance, even if somebody else signs. |
| `unchecked_never_clears` | The inventory must be checked. |
| `same_signatures_different_recusal` | Two identically signed histories differ in retained control. |
| `no_signing_classifier` | The signing summary cannot classify both examples correctly. |
| `missing_or_disputed_stage` | Missing or unverified required stages fail; the checked empty case is allowed for an empty rule. |

This is a test of one specified exclusion rule, not a legal conclusion
or an authority to execute. A person may be allowed to supply evidence
on the record, may be recused from one matter but not another, or may
be required to take a narrowly defined emergency step. The applicable
rule must distinguish those roles from decisive authority. The model
does not prove testimony truthful, discover hidden vetoes, detect
pressures, establish lawful replacement authority, decide conflicts of
interest or guarantee fairness. It also does not infer actual exercise
from effective control or motives from a relationship. It tests the
supplied inventory only. Tests enumerate finite combinations without
claiming formal Python refinement.

For the general route-dependence question, see [Power](POWER.md) and
[Book III’s depot example](../book/III/02-veto.md).
