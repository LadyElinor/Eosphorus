# The grant that arrived later

At noon an office records grant **old**. At one it revokes that grant. At two
it records grant **new** for the same reference. At three an auditor asks what
the resolver would have returned at half past twelve.

Sorting the complete archive and testing only **new** answers “not yet
inserted.” That is true of **new** and false of the archive at half past
twelve: **old** was active then. Selecting the record active at the query time
returns **old**. At one and at half past one it returns no grant. At two it
returns **new**.

The example does not say that either grant was authentic or rightful. It says
that a future record cannot rewrite the answer to a historical query. An
overlap should be rejected as an invariant failure, not resolved by sort
order.
