# Affiliation projection

[AffiliationProjection.lean](AffiliationProjection.lean) represents a group
with an ID and member list. Pair support excludes self-pairs; weight counts
supporting supplied group rows. For the complete finite three-member
example, one three-member group and three two-member groups have the
same weighted pair projection. They give opposite answers about a
common three-member affiliation and different withdrawals when group 1
is removed. Two general list theorems characterize preservation of a
group whose ID was not withdrawn and the subset direction of retention.

The source of group identity is stipulated, not verified. Unique IDs are
assumed for a count of distinct groups; the Python helper rejects repeats
and canonicalizes duplicated members, while the Lean model counts group
rows without enforcing unique IDs. There is no refinement proof. The
three-member counterexample does not depend on any axioms; the two
membership results use propext.

The Python helper preserves the exact supplied supporting IDs and
distinguishes affected links from links with no surviving support.
Neither model proves that affiliations are independent sources,
simultaneous activities, current appointments, or causal influence.
They also do not show that deleting an actor from a real institution
would remove its relationships: this is removal of records, not an
intervention on a social system. A weighted projection remains adequate
for the exact pair-count question.

[Exercise](../cases/affiliation-triangle.md) · [Book III coverage](../book/III/08-coverage.md)
