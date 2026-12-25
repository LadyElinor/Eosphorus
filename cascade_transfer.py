"""Synthetic award 42. Advisory output only. No payment, dispatch or contact."""
from dataclasses import dataclass, replace
from itertools import product
import json

from cascade_pairs import pairs
from frontier_warrant import assess


@dataclass(frozen=True)
class Credit:
    case: int = 42
    revision: int = 1
    amount: int = 100
    received: int = 4
    verified: bool = True


CREDITS = {
    "absent": None,
    "other-award": Credit(case=43),
    "old-revision": Credit(revision=0),
    "unverified": Credit(verified=False),
    "exact": Credit(),
}
BASE = next(p.before for p in pairs() if p.name == "expiry")


def snapshot(accepted, withdrawn, credit, now):
    """The tick 3 offer shortens review by one tick only if accepted.
    Withdrawal takes effect at tick 5. Review expiry is outside this grid.
    """
    if type(accepted) is not bool or type(withdrawn) is not bool:
        raise ValueError("expected two Boolean premises")
    if type(now) is not int or now not in (5, 8, 9, 10):
        raise ValueError("outside the four observation ticks")
    review = replace(BASE.review, authority_current=not withdrawn, valid_until=12)
    blockers = assess(review, replace(BASE.live, now=now))
    payer, due = (8, 9) if accepted else (3, 10)
    evidence = CREDITS[credit]
    settled = (evidence is not None and evidence.verified is True
               and (evidence.case, evidence.revision, evidence.amount) == (42, 1, 100)
               and evidence.received <= now)
    jobs = [] if settled else [(payer, "verifyPayment")]
    jobs.append((4, "investigateRule"))
    if now >= due:
        jobs.append((5, "escalateReview"))
    return dict(accepted=accepted, withdrawn=withdrawn, credit=credit, now=now,
                blockers=blockers, payer=payer, deadline=due, escalation_owner=5,
                jobs=jobs, payment_verified=settled)


def matrix():
    return [snapshot(*args) for args in product((False, True), (False, True),
                                                CREDITS, (5, 8, 9, 10))]


if __name__ == "__main__":
    print(json.dumps(matrix(), indent=2, sort_keys=True))
