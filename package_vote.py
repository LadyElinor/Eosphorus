"""Synthetic additive-vote witness, not a model of actual voter psychology."""


def witness(package: tuple[bool, ...], component: tuple[bool, ...]) -> tuple[tuple[int, int], ...]:
    """Keep package totals fixed at ±1 while selecting a component sign."""
    if len(package) != len(component):
        raise ValueError("profiles must describe the same number of voters")
    if any(type(v) is not bool for v in (*package, *component)):
        raise ValueError("only binary votes are represented")
    return tuple((1 if c else -1, (1 if p else -1) - (1 if c else -1))
                 for p, c in zip(package, component))
