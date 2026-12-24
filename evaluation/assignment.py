"""Prospective assignment generator, for custodian only.

No case content is used. Keep the output and seed private until review deposits
close. An exposed example or a generated schedule is not a registered trial.
"""
from random import Random


def schedule(strata, analysts, seed):
    if (type(strata) is not dict or len(strata) != 4
            or any(type(k) is not str or not k or type(v) not in (list, tuple)
                   or len(v) != 3 for k, v in strata.items())
            or type(analysts) not in (list, tuple) or len(analysts) != 4
            or type(seed) is not int):
        raise ValueError("require four 3-case strata, four analysts and integer seed")
    cases = [c for group in strata.values() for c in group]
    if not all(type(x) is str and x and x.strip() == x for x in [*cases, *analysts]):
        raise ValueError("require nonempty canonical opaque identifiers")
    if len(set(cases)) != 12 or len(set(analysts)) != 4:
        raise ValueError("duplicate identifier")
    rng = Random(seed)
    groups = sorted(strata)
    rng.shuffle(groups)
    people = sorted(analysts)
    rng.shuffle(people)
    baseline, intervention = people[:2], people[2:]
    pairs = [(a, b) for a in baseline for b in intervention]
    rng.shuffle(pairs)
    assigned = {a: [] for a in people}
    for omitted, name in enumerate(groups):
        values = sorted(strata[name])
        rng.shuffle(values)
        selected = [p for j, p in enumerate(pairs) if j != omitted]
        rng.shuffle(selected)
        for case, (a, b) in zip(values, selected):
            assigned[a].append(case)
            assigned[b].append(case)
    for person in assigned:
        rng.shuffle(assigned[person])
    return {a: {"arm": "baseline" if a in baseline else "intervention",
                "cases": assigned[a]} for a in sorted(assigned)}
