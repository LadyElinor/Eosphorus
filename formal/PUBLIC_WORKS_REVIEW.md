# PUBLIC-WORKS-001 — a common account and a timely account

[Book III XXIX](../book/III/29-what-the-public-receives.md) ·
[Lean](PublicWorksReview.lean) · [Python](../public_works_review.py) ·
[tests](../tests/test_public_works_review.py) ·
[dated source note](../integration/notes/RAIL-001.md).

Two related, conditional checks extend the
[concession comparison](CONCESSION_REVIEW.md) and
[responsible urgency](REFORM_REVIEW.md) without replacing them.

## Cost bridge

Suppose the original headline estimate is retained work before plus
removed work before, and the revised estimate is retained work after
plus added work after. All amounts must share a price convention, scope
partition, valuation date, uncertainty/contingency method and accounting
boundary, with no overlap or omitted residual. Compare costs of retained
work on the established matching basis. A negative headline change can
coexist with positive common-scope change: both 100 to 80 estimates can
mean either 100 to 80 for unchanged work or 60 to 80 for retained work
with a removed element originally costing 40. If headline cost declines
and retained cost grows, priced removals exceed priced additions under
this exact bridge.

The strongest objection is that a smaller or redesigned project may be
a better option. The bridge measures comparable costs, not benefits,
legality or quality. A redesign may make any retained-scope mapping
uncertain; disclose this and withhold the common-scope conclusion rather
than forcing a correspondence. Financing, risk, inflation, external
contributions and transferred duties need separate matched accounts.
Python withholds the common-scope change for unknown or negative
comparability. Lean assumes the disjoint comparable partition as input.

## Liquidity

For each payment cutoff, add opening usable cash to receipts usable by
that cutoff and compare with cumulative obligations due by the cutoff.
Do not double-count a promise when delivered; include an actual advance
and its later repayment and charges in the right accounts. Cash subject
to restrictions, unsold bonds and projected future revenues cannot be
counted as available absent a supported legal and operational route.
Within a cutoff assume the supplied receipts are usable before payment;
finer timing and ring-fenced balances need finer or separate ledgers.

With zero opening cash, five due at each of two dates, schedules
receiving (5, 5) and (0, 10) have the same horizon total. Only the first
covers both cutoffs. A fee for advancing later cash can move a deficit to
the second cutoff. The exact horizon total is necessary, not sufficient.
The strongest objection is that lawful financing or rescheduling may
change the feasible schedule; evaluate that changed schedule including
its debt service, cost, risk, authorization and displaced obligations.
No arithmetic test by itself warrants borrowing or declares insolvency.

The Lean model uses two complete cutoffs, and proves the identities,
strict implications and non-identifiability claims. The Python exercise
supports any finite ordered roster, propagates missing values as unknown
unless an earlier exact shortfall already blocks, and rejects malformed
amounts and mismatched rosters. An empty complete roster vacuously passes
without establishing that there are no real duties. No formal refinement
between the Python implementation and Lean model is claimed.

The nine regression tests include 625 exact bridge cases and 2,187
three-cutoff schedules, missing and invalid input, equal-total
counterexamples and a financing-fee case. Neither model authenticates
records, verifies actual affordability, infers intent or authorizes an act.
