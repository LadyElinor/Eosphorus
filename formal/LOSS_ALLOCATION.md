# LOSS-ALLOCATION-001 · The protection that changes the choice

[Lean](LossAllocation.lean) · [Python](../loss_allocation.py) ·
[tests](../tests/test_loss_allocation.py) · [Book III XXVIII](../book/III/28-the-road-we-might-have-kept.md) ·
[documentary note](../integration/notes/LOSS-001.md).

## Fixed comparison

Two available actions and two equally probable states, with the same
monetary basis, horizon and decision-time information. The actor is
stipulated risk-neutral. The supplied private payoff excludes the
particular support and fee at issue. They are recomputed consistently
for each action. Support is a nonrepayable transfer in the given state;
a fee is paid once in either state by the same private claimant. These
are stylized flows, not loan principal, gross contract payments or
predicted asset recoveries. All magnitudes below are invented.

| Action | Good payoff | Bad payoff | Good support | Bad support | Fee | Base mean | Supported mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Safer baseline | 8 | 8 | 0 | 0 | 0 | 8 | 8 |
| Riskier, uninsured | 20 | -10 | 0 | 0 | 0 | 5 | 5 |
| Riskier, guaranteed | 20 | -10 | 0 | 10 | 0 | 5 | 10 |
| Riskier, priced | 20 | -10 | 0 | 10 | 5 | 5 | 5 |

Twice the mean is the exact integer score. Let the base gap be the
safer action's score minus the riskier action's score, and the transfer
wedge be the riskier action's net transfer score minus the safer
action's net transfer score. A strict reversal occurs exactly when
the gap is positive and strictly below the wedge. The same net transfer
leaves the strict ranking unchanged. A common fee on both actions does
not alter their supported ordering; an appropriately differentiated
fee can remove this particular reversal. An equal score is a tie,
not evidence that the actor will choose either action.

Both uninsured and guaranteed cases can end in the good state with
identical private payoff, assistance and fee receipts. The contingent
terms made different choices attractive before the outcome; zero
realized support is not evidence that there was no exposure or
incentive effect. This does not establish that a real decision-maker
anticipated a rescue or acted on that anticipation.

## What the model does not measure

An insurance arrangement can pool losses fairly, enable worthwhile
investment, or protect parties from systemic harm. A guarantee may
cover a risk controlled by the government, not the operator. The
efficient allocation of risk may be asymmetric. Risk reduction, risk
aversion, private capital requirements, information asymmetry, uncertain
probabilities, risk selection, behavioral response, liability priorities,
time value, default correlations, administration, liquidity and
externalities can all matter. Even a correctly priced expected
transfer does not establish adequate reserves or eliminate moral hazard
under other assumptions. A common fee may affect entry or participation,
although it does not change the conditional ranking here. The public
net transfer in this exercise is not a social loss or a fiscal cost
estimate for a real action. A no-reversal finding is not a blanket
finding of aligned incentives.

Require a matched, independently supported set of real options and
states and distinguish ex ante contingent exposure, realized funds,
recoveries, beneficiaries, and public value. Compare service continuity
and feasible alternatives, including orderly reorganization, direct
protection of third parties, temporary liquidity, explicit subsidy and
no intervention. Any emergency measure still requires lawful authority,
adequate funding, review and a practical exit. No model result
authorizes withholding aid from vulnerable people to punish an owner.

The nine Lean implications and non-identification results operate
on complete stipulated inputs without a claim of empirical inference.
Python also withholds a comparison when its common basis is not
established and rejects invalid types. Ten tests include exhaustive
11,664 ordered pairs of 108 small actions, a strict reversal, a tie,
same good-state receipts, negative net transfers and two fee controls.
The Python code and the Lean argument are related exercises, not
a mechanically established refinement.
