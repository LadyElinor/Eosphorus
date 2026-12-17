# The receipt that was never counted

The office expected two dispatches. The first produced a complete receipt: all
four fields on its form were present. The second produced no receipt row.

Its dashboard averaged the rows in the receipt table and reported 100 percent
completeness. Nothing in that arithmetic was false. The denominator answered a
smaller question: how complete were the receipts that existed?

Mara added an expected-step register. The answer became one receipt out of two
expected dispatches. She did not mark the missing dispatch as a failed delivery;
the absent receipt could not settle whether anything was sent. She marked its
status unknown and assigned recovery of the event record.

On the next line the dashboard listed an irreversible action with no
confirmation violation. A confirmation did exist on the same step, but it
approved a credential change, not the purchase. Time proximity had been used
as object identity.

## Try the substitutions

1. Give the second dispatch a receipt whose caller declares five of four fields
   present. Should the ratio exceed one, be clipped, or fail validation?
2. Keep the same-step confirmation but bind it to another target. What has been
   confirmed about the purchase?
3. Let the missing receipt be the only candidate that might violate policy.
   What are the lower and upper violation counts?
4. Suppose an external event log proves the second dispatch never occurred.
   Which status changes, and which receipt claim remains false?

The case is fictional. It demonstrates denominator and binding failures; it
does not estimate how often either occurs in deployed systems.
