# Two ledgers: a question and its referent

*Invented exercise; no assertion about a historical account.*

A clerk receives a recorded payment ledger that lists 60 and 50 units
and a total of 100. The ledger points to a note labeled S. The register
has a matching case fingerprint, but two local repositories disagree on
what S says: one says the first line was approved, the other says rejected.

1. Under an exactly-one-field arithmetic-error hypothesis, enumerate the
   possible corrected ledgers. Which is established by the excess alone?
2. What changes if the declared total was independently authenticated?
   If the bank record was authenticated, does it establish delivery?
3. Why is a repeated case fingerprint compatible with different source
   bodies? Which version would a second reviewer actually see?
4. How can a reviewer retain both reported figures and competing repairs
   without unnecessarily freezing unrelated payments?
5. Which independent sources, dates and decision rules could eliminate a
   candidate, and who owns the next step?

**Working answer.** The three candidate ledgers are (50,50,100),
(60,40,100) and (60,50,110). They are not predictions or guilt findings.
The authenticated total eliminates the third under the toy hypothesis.
A bank statement may not establish delivery. Both source bodies have the
same identifier, so a digest of only the case cannot discriminate.
Commit to supplied referent contents or use already bound immutable
identities; distinguish that integrity check from the evidence necessary
to select a repair. Keep the decision narrowly scoped, with a route to
challenge and a dated reopening trigger. A known materiality tolerance
may justify reporting without a hold, not inventing the missing evidence.

**Limits.** Real ledgers can have omissions, duplicates, compensating
errors, different currencies, accruals and rounding. The toy model deals
only with nonnegative integer units and exactly one changed numeric field.
A balanced result is not proof that any recorded payment occurred. Direct
source binding neither validates underlying documents nor follows nested
links; a hash is not a theorem of collision freedom.
