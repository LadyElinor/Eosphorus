# VOTE-001 · Package vote and component preference

[Lean module](PackageVote.lean) · [Python witness](../package_vote.py) ·
[Exercise](../cases/package-vote.md) ·
[Book III](../book/III/14-council-warrant.md#a-vote-on-the-bargain)

For a binary package vote p and chosen binary target-component preference
c, define signed true = 1 and signed false = −1. Assign the target
valuation signed c and the remainder signed p minus signed c.
Their sum is exactly signed p.

- `vote_witness` checks both signs and the exact sum for all four
  binary pairs.
- `any_component_profile` constructs compatible valuations for any
  finite roll call and any chosen target preference profile, even with
  no voters. This proves non-identification in this model, not an
  actual-world distribution of hidden preferences.
- `positive_if_rest_nonpositive` shows why an additional warranted
  restriction can matter: a strictly positive package total and
  nonpositive remainder require a positive target valuation.

The model permits unobserved offsetting valuations and assumes votes
are sincere binary signs of additive integer valuations. It does not
model abstention, ties, strategic votes, procedural obligations,
nonadditive bargains, or enforceable legal authority. No inference of
a particular hidden intention, coordination or causal responsibility
is proved. Python exhausts all 1,365 pairs of profiles of sizes zero
through five, plus additional boundary cases; there is no proof of
Python refinement.
