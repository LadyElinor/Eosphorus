# Collective action and individual performance — COLLECTIVE-ATTRIBUTION-001

A record of a collective action and a roster do not distribute the act
to every member. Even if some listed member must have performed it,
two otherwise identical rosters permit different actual performers.
A recorded joint action need not have exactly one performer.

The [Lean model](CollectiveAttribution.lean) gives a two-member finite
counterexample, excludes the empty performer set only under a supplied
member-performance requirement, and proves the last-member implication
when the other member is affirmatively excluded.

The [Python bounds](../collective_attribution.py) generalize the finite
roster: given checked positive and negative performance observations,
report the intersection and union of compatible performer sets. Every
positive is necessary, every non-excluded member possible. If at least
one listed member must have performed the act, only a singleton
non-excluded set supplies another necessary member. Empty or contradictory
candidate sets under that requirement are rejected. The [tests](../tests/test_collective_attribution.py)
enumerate the compatible worlds of a three-member roster under each of
54 patterns of observations and requirement, including inconsistent ones.

Distinguish these premises:

- Same exact act, occasion, identities and checked observations.
- An independently established collective action.
- If used, an independently established requirement of personal
  performance by at least one of the listed members, not merely a
  complete roster or institutional attribution.

An institution can act through an outside agent. A duly recorded unanimous
vote can establish each member's vote without separate documents, where
the record binds every vote; it still does not demonstrate each person's
subsequent execution or motives. Collective legal and moral obligations,
supervisory failures and duties to repair have independent warrants.
This is not an inference of innocence from an absent personal receipt,
a rule of legal liability, or an authentication of the observations.
See [affiliation projection](AffiliationProjection.lean),
[representation scope](RepresentationScope.lean) and
[shared obligation](SharedObligation.lean) for different questions.
