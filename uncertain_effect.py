"""Matched, fictional handoffs. The policy sees papers and reports, never the world."""
from dataclasses import asdict, dataclass, replace
from itertools import product
import json


@dataclass(frozen=True)
class Duty:
    case: int = 42
    revision: int = 1
    destination: int = 51
    amount: int = 100
    owner: int = 3
    tenure: int = 0
    since: int = 0
    review: int = 6
    due: int = 7

    @property
    def key(self):
        # Equivalent to the Lean key with the payload made explicit.
        return self.case, self.revision, self.destination, self.amount

    def transfer(self, owner, tick):
        if owner == self.owner or tick <= self.since:
            raise ValueError("expected a new accepted tenure")
        return replace(self, owner=owner, tenure=self.tenure + 1, since=tick)


@dataclass(frozen=True)
class Observation:
    key: tuple
    tenure: int
    seen: int
    through: int
    finding: str


@dataclass(frozen=True)
class Approval:
    basis: Observation
    owner: int
    issued: int
    expires: int
    revoked: int | None = None


def reconsider(duty, tick, check, grant):
    """No sender assertion, timeout or elapsed time proves what was delivered."""
    if check.key != duty.key or check.tenure != duty.tenure:
        return "reconcile"
    if not duty.since <= check.seen <= tick <= check.through:
        return "reconcile"
    if check.finding == "credited":
        return "verify-receipt"
    if check.finding not in ("fenced-failure", "same-key"):
        return "reconcile"
    if (grant is None or grant.basis != check or grant.owner != duty.owner
            or not check.seen <= grant.issued <= tick < grant.expires
            or (grant.revoked is not None and tick >= grant.revoked)
            or tick >= duty.due):
        return "review-authority"
    return "submit-same-key"


WORLDS = ("failed", "credited", "in-flight")
POLICIES = ("blind", "wait", "reconcile", "same-key")


def trial(world, policy, fresh=True, receipt_tick=6):
    """The original is already in flight in one history. No new calls to a bank."""
    if world not in WORLDS or policy not in POLICIES or receipt_tick not in (6, 9):
        raise ValueError("outside the published design")
    original = Duty()
    duty = original.transfer(8, 3)
    # The predecessor tries to act AGAIN after returning. Its old approval is live
    # by date, but names the preceding tenure. An earlier message can still land.
    old = Observation(original.key, 0, 1, 8, "same-key")
    stale = Approval(old, original.owner, 1, 9)
    effects, received, trace = [], [], []
    keyed = policy == "same-key"

    def post(tick, source):
        if keyed and any(e[1] == duty.key for e in effects):
            trace.append((tick, source, "duplicate suppressed"))
            return
        effects.append((tick, duty.key))
        trace.append((tick, source, "effect"))

    if world == "credited":
        post(2, "original")
    trace.append((3, "accepted", duty.owner))
    if keyed:
        finding = "same-key"
    elif policy == "reconcile" and world == "failed":
        # Extra, authenticated terminal response to a lookup. Silence is insufficient.
        finding = "fenced-failure"
    else:
        finding = "unknown"
    check = Observation(duty.key, 1, 4, 7, finding)
    grant = Approval(check, duty.owner, 4, 7) if fresh else None
    action = reconsider(duty, 4, check, grant)
    if policy == "blind":
        action = "submit-same-key" if fresh else "review-authority"
    if policy == "wait":
        action = "wait"
    trace.append((4, "decision", action))
    if action == "submit-same-key":
        post(4, "successor")
    stale_action = reconsider(duty, 5, old, stale)
    trace.append((5, "returning officer", stale_action))
    if stale_action == "submit-same-key":
        post(5, "returning officer")
    if world == "in-flight":
        post(5, "original")
    # The receiving office supplies an independent, complete account at 6 or 9.
    for tick in (6, 7, 9):
        if tick == receipt_tick:
            received.extend(effects)
            trace.append((tick, "receiving record", len(received)))
        if tick == duty.review:
            escalated = len(received) != 1
            if escalated:
                trace.append((tick, "escalate", duty.owner))
        if tick == duty.due:
            open_at_due = len(received) != 1
    return dict(world=world, policy=policy, fresh=fresh, receipt_tick=receipt_tick,
                duty=asdict(duty), check=asdict(check), decision=action,
                late_actor_blocked=stale_action != "submit-same-key",
                duplicates=max(0, len(effects) - 1), unserved=not effects,
                escalated=escalated, open_at_due=open_at_due,
                open_at_end=len(received) != 1, trace=trace)


def experiment():
    rows = [trial(*args) for args in product(WORLDS, POLICIES, (True, False), (6, 9))]
    summaries = []
    for fresh, policy in product((True, False), POLICIES):
        group = [r for r in rows if r["fresh"] == fresh and r["policy"] == policy]
        summaries.append(dict(policy=policy, fresh=fresh, trials=len(group),
                              **{k: sum(r[k] for r in group) for k in (
                                  "duplicates", "unserved", "escalated", "open_at_due",
                                  "open_at_end", "late_actor_blocked")}))
    return {"synthetic": True, "model_calls": 0, "external_actions": 0,
            "summary": summaries, "trials": rows}


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2, sort_keys=True))
