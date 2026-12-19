# A receipt after the deadline

At four the new clerk sees a blank line. She knows the old office sent the request. Did anyone receive the money?

Ask her to decide between paying again and doing nothing. If she could always answer correctly from that line, she could tell the difference between a failed payment and a credit awaiting acknowledgment. The line is identical in both histories. Book I's result about what a record can establish now applies to the clerk's choice.

She has another responsibility. She can ask the receiving office, arrange protection while she waits, or seek a route on which a second request cannot create a second charge. That work still needs an owner when permission to pay runs out.

## What was checked

[Lean](UncertainEffect.lean) uses the existing succession register, including the service clock, mandate, staff, access requirements, absence and tenure checks. The check supplied as current must match the service and the observation being approved. It must cover the finish. The key stays with the promise through every accepted transfer. The former approval fails. A separate proof shows why an atomic provider that remembers the key suppresses duplicates across an arbitrary sequence of submissions. It assumes one effect per matter and revision, a complete history and a provider that retains keys through all delayed arrivals. The proof cannot make a non-atomic or forgetful service safe.

[Run the payment comparison](../uncertain_effect.py) with `python uncertain_effect.py`. Run `bash formal/check.sh` and `python -m unittest discover -s tests -v` from the repository root. This Python illustration uses instantaneous posting, explicit payload fields and a first review at tick 6. It exercises the distinction in a different domain from the Lean ride. It is not a translation validation.

At 2 the original fails, posts or stays in flight until 5. At 3 a designated successor accepts the duty, preserving review at 6 and deadline at 7. At 4 the successor acts or waits. At 5 the predecessor tries to act again under the old approval. A separate receiving report arrives at 6 or 9. Four policies × three histories × two report times × two authority states give 48 exposed, deterministic scenarios. The predecessor's fresh attempt is rejected in all 48. An instruction already in transit can still land.

| With a new approval, six cases per policy | Duplicate effects | Unpaid at 7 | Unresolved at 7 | Unresolved at 9 |
| --- | ---: | ---: | ---: | ---: |
| Retry blindly | 4 | 0 | 5 | 4 |
| Wait for the account | 0 | 2 | 4 | 2 |
| Query for final failure | 0 | 0 | 3 | 0 |
| Submit with the original protected key | 0 | 0 | 3 | 0 |

Without approval, each policy leaves two unpaid, four unresolved at 7 and two unresolved at 9. One additional lookup gives the reconciliation policy a truthful, terminal failure response at 4 when available. The keyed policy has a stronger provider. These advantages are assumptions with real implementation costs. Remove both guarantees and the initial dilemma returns. All cases assume a working receiving register by 9. No proof of eventual recovery, human benefit or model behavior follows.

[Anthropic’s study](https://www.anthropic.com/research/multi-agent-governance) and [Table B3](https://assets.claude.com/370ca1b8e459f5a9ad719f95eaca28eddcc0edfd.pdf) motivate the absent-owner comparison. The late original, payment and timings are additional design cases. The companion [Answerable Care](https://github.com/LadyElinor/AcccountableCare) checks the balance, destination, challenge and inquiry separately.
