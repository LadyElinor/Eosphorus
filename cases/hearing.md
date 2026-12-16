# A hearing before the list closes

*A fictional exercise in public administration. Run `python3 inquiry.py` from the repository root.*

An appeal reaches the town office on Thursday. The resident can attend either an early hearing or a late one, but only one of the two fits their day. The clerk has no idea which. The booking list closes at 10 a.m. The decision to reserve a place must be made by then. The hearings themselves take place later.

The usual form asks why the resident cannot attend the first sitting. A new clerk crosses out *why*. Then she wonders whether she even needs to ask *which*.

## What we have assumed

The town promises a usable opportunity. A resident can decline. Both sittings are accessible. Each reservation costs one fictional credit. The first clerk can cover either sitting. Holding a place at both requires an extra clerk for the late sitting, with one place released when the resident chooses. We assume spare capacity and no displacement in the first comparison. There is only **one applicant** and there are two possible accounts of their schedule.

For this exercise an exact, unopposed staffing report suffices to count the second clerk as available. That is a deliberately weak evidentiary rule. A real office would need to check reliability, the actual shift and the effect on other applicants. The deadline and the officer's authority are separate constraints. Both include the stated last hour.

## Read the record in order

| Step | Information available | What changes |
| --- | --- | --- |
| 1 | A schedule lists a second clerk. An office circular repeats it. | Two reports have one supplied origin. Neither authenticates the other. |
| 2 | One credit is available. Assume the resident will answer accurately before the cutoff. | Ask for the slot alone. Either answer has a matching reservation. The reason can remain private. |
| 3 | Allow a reply to go missing under either schedule. | On that branch no single one-credit reservation covers both possibilities. Answers can still help the people who give them. |
| 4 | A second credit becomes available while the roster stands. | Reserve both slots for the resident to choose between. No advance reply is needed. |
| 5 | The second clerk calls to contest the schedule. | Both accounts remain visible. Under the stated rule the office can no longer rely on the two-slot offer. |
| 6 | Alternatively, keep the original schedule and wait until 11. | Even accurate information arrives too late to book through this channel. |
| 7 | Return to step 4. Add a resident schedule compatible with neither slot. | The previous guarantee fails. A third time, another format or a protected extension needs consideration. |

The program separates the alternatives in steps 5–7. It makes no inference about whether the hearing took place, whether the resident trusted the office or whether the decision on the appeal was right.

## Make the decision answerable

Suppose the call comes at 9. Our proposed procedure would assign the scheduling supervisor the job of verifying cover immediately. The clerk can ask for a preferred slot without demanding a reason, if contact is permitted. In parallel, the appeals officer should seek an authorized extension before 10 in case both routes fail. The simulation contains no extension power. It cannot invent one to make the rows come out well.

Leave a record of the competing accounts, the responsible office, the last useful time, the request for protection and the actual response. If the transfer to the supervisor is refused, ownership stays with the original office. If the deadline passes, examine the lost opportunity even if a later appeal succeeds.

## Change a premise

Run this from the root with Python 3.11 or later.

```python
from inquiry import RECORDS, hearing

case = dict(ask=False, silence=True, reports=RECORDS[:2], decision_at=10)
print(hearing(**case))                         # either slot can be offered
print(hearing(**case, authority_until=9))      # commission has expired
print(hearing(**case, add_absent=True))        # the offer misses someone
print(hearing(**(case | {"reports": RECORDS})))  # staffing is disputed
```

**The strongest objection.** Holding two places may make someone else's hearing impossible. If that happens, the original table is too small. Describe both applicants together and test allocations of the same two places. An office that can make a private offer for each person considered separately may have made two promises it cannot keep together.

## The promise made twice

Now bring in a second applicant. There is one early place and one late place. Each can be reserved for at most one person. The office knows the two residents need opposite appointments but does not know which person needs which. Both schedules remain possible when reservations must be finalized.

| Schedule | Resident A needs | Resident B needs | A booking that works if we know the schedule |
| --- | --- | --- | --- |
| Morning for A | Early | Late | Reserve early for A and late for B |
| Morning for B | Late | Early | Reserve late for A and early for B |

Consider either person alone. Reserving both times for them protects their opportunity in both schedules. Consider either schedule alone. One appointment each works perfectly. Yet no single set of exclusive advance reservations can guarantee both opportunities. In the first schedule A needs the early place. In the second B needs that same place. An unchanging book would have to assign it twice.

The office has counted the same hour in two promises. There are enough hours to serve both residents in either actual schedule. The difficulty arises from **when the office binds each hour to a name**.

One possible reform is to staff both sittings and let the two residents use whichever they can reach, without assigning names beforehand. Given opposite needs and no competing demand, one person can use each. That arrangement changes the rule requiring advance holds. It need not disclose the reason for a preference, although arrival reveals the time. If both need the early sitting, this proposal fails. Test that possibility before adopting it.

The three results in `Eosphorus.Shared` check the claims about exclusive reservations. The Python test examines all 16 possible booking patterns. Nine respect exclusivity and none covers both schedules for both residents. Whether an alternative booking process is lawful, fair and workable in any real office remains open.

[Inspect the formal argument](../formal/README.md)
