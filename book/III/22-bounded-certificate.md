# The last checked window

Some of the most disciplined work we reviewed is also the clearest warning
against overstatement. At the fixed RH Prime Centers revision, integer
certificates cover every real scale in a declared finite interval. They do not
merely sample the endpoints. The verifier cuts the range at every relevant
change of slope, checks possible interior minima after normalization and runs
a synthetic case whose endpoints pass while its interior fails. A separate
calculation reproduces the smaller windows. The result is unconditional on its
finite range. [Finite result and scope](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/README.md#what-the-verifier-measures) · [Interior regression](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/extension/check_interior.cpp)

The repository is equally clear about what remains open. Its route to the
larger theorem needs qualifying windows arbitrarily far out. The finite
certificate does not establish that recurrence. Its formal and analytic work
reduces another route to a signed estimate over arbitrarily late windows, then
states that estimate as the outstanding hypothesis. [Relation to the larger
claim](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/README.md#relation-to-the-riemann-hypothesis) · [Open signed
estimate](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/notes/critical-line-budget.md#research-decision)

This is not a weakness in the certificate. It is an achievement of scope.

## Three questions that look like one

1. **Did the listed points pass?** A finite table can answer this.
2. **Did every point between them pass?** That needs a rule connecting the
   listed points to the interior: piecewise structure, curvature, monotonicity
   or another warranted bridge.
3. **Will another qualifying interval occur?** That needs a recurrence
   argument. Complete coverage of one bounded interval does not supply it.

The first source certificate answers the second question by inspecting every
affine piece. Its Lean grid theorem answers a related finite-spectrum question
by subtracting a proved curvature allowance between nodes. Both methods show
why “we checked many points” and “we checked the continuum under stated
premises” are different claims. [Grid-to-interval theorem](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/formal/WindowCertificate.lean#L44-L110)

They do not answer the third question. For every finite cutoff, two histories
can agree at every inspected position and disagree about whether any later
qualifying position ever appears. The [Lean countermodel](../../formal/BOUNDED_CLAIM.md)
formalizes that elementary limit. It is not a claim about primes. It identifies
the missing logical bridge in any finite-to-recurring promotion.

## When a proof budget fails

The checkpoint-loss study supplies a second lesson. Starting from one measured
margin, charging every downward step eventually spends more than that starting
margin even though recoveries keep the actual deficit positive over the whole
finite range. Re-evaluating the margin at intermediate checkpoints yields five
finite blocks for the largest listed window. The source explicitly refuses to
treat that observed block count as a uniform late-scale bound. [Loss, recovery
and finite blocks](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/notes/checkpoint-loss.md)

So the failure of one sufficient accounting rule is not the failure of the
property. Conversely, repairing the accounting on one finite range is not a
proof that the number of repairs remains bounded elsewhere. This matters in a
public office. A reserve may be enough after three replenishments this month.
That does not prove the same replenishment schedule works every winter. If a
conservative screen exhausts its budget, the office should report the failed
warrant, not silently report the underlying hazard as present or absent.

## The strongest objection belongs in the result

The same repository constructs a modified system that preserves the local
short-interval estimates used by one proposed interpolation argument while
forcing opposite late behavior. The modification breaks a deeper arithmetic
identity. It therefore does not refute the real prime statement. It does show
that the proposed local estimates alone cannot prove the desired anchor
claim. [Countermodel and its limit](https://github.com/LadyElinor/RH-Prime-Centers/blob/d79d0b207acba2bbc32e9730971fc88bcb57f161/notes/quartic-anchor-margin.md#why-the-local-prime-count-estimates-alone-leave-a-gap)

That is exemplary objection handling. A countermodel should say exactly which
premises it preserves and which one it abandons. Its work is to defeat an
inference, not to impersonate the world.

## A constitutional receipt for a bounded result

Before a finite result enters a public judgment, record:

- the exact revision, target, interval and denominator;
- whether every point is checked or which bridge covers the interior;
- the inputs, assumptions, rounding direction and replay result;
- the larger proposition someone wants the result to support;
- the missing premise between the bounded result and that proposition;
- the strongest preserved counterexample or failed method;
- the next observation, responsible office and reopening condition.

An external theorem may lawfully provide a missing bridge when its statement,
version and assumptions fit. That makes the conclusion conditional on that
theorem; it does not turn the finite computation into the theorem's proof.
Likewise, a kernel replay verifies consequences of formal premises. It does not
authenticate numerical inputs, settle an analytic estimate left open in prose
or authorize a civic act.

> A closed interval can be complete without being the future.

[Try the fictional window](../../cases/last-window.md) · [Formal boundary and
limits](../../formal/BOUNDED_CLAIM.md) · [Integration checkpoint](../../integration/notes/RHPC-001.md)
