# DEPENDENCY-CLOSURE-001 · Check obligations behind obligations

A direct-neighbor check is insufficient when its mandatory requirements
have further mandatory requirements. The declared graph must record a
leaf explicitly; an absent declaration is not a proof of no dependency.

[Python](../dependency_closure.py) traverses the selected roots, returns
the reached roster and separates keys with missing declarations from
keys with missing verification. It accepts receipts as supplied, not
as authenticated. Cycles terminate; disconnected requirements do not
block this scope. Empty roots establish only a vacuous scoped result.
Exact keys avoid silent alias conversion.

[Lean](DependencyClosure.lean) defines reachability through finite
paths and completeness relative to a stipulated relation and readiness
predicate. Six declarations: root, direct and two-hop consequences,
closure induction, monotonicity in readiness, and an explicit
three-node counterexample to sufficiency of direct checks. The Lean
model does not prove Python refinement, authenticate receipts, or
establish that the declared graph corresponds to real obligations.

A real decision may allow alternatives, substitutions, contingencies
or emergency exceptions. This graph is mandatory conjunction only;
a legitimately revised warrant may have a different graph. A cycle
with all members ready need not possess a feasible delivery order.
Roster completeness, independently observed performance, expiry,
identity, authority and opportunity to challenge all require other
evidence.

Eight tests include 4,096 graph/receipt combinations checked against
an independent finite transitive-closure calculation.
