# Preserve rival candidates before settling a name

[Lean](AliasCandidates.lean) · [Python](../alias_candidates.py) ·
[Tests](../tests/test_alias_candidates.py)

An exact label may correspond to several keys in a bounded index;
several labels may correspond to one key. A last-write-wins dictionary
can conceal ambiguity. Retain the distinct matching keys with no
choice based on row order. A sole visible candidate is distinct from
a unique candidate in a checked, complete, bounded roster.

The Python receipt reports the complete set of exact matches in the
supplied rows, a unique observed candidate if one exists, and a
scoped candidate only when both scope and completeness are stipulated.
Blank values must be separately accounted for; no silent normalization,
fuzzy matching or automatic alias expansion occurs. A new rival
reopens uniqueness. Missing aliases do not mean that the entity does
not exist, and apparent matches across periods may reflect succession,
share classes, reporting errors or duplicate keys. Even a scoped
candidate is not a verified identity, legal relationship, or authority.

The Lean model proves conditional results about an abstract candidate
predicate, not the accuracy, parsing, completeness or temporal validity
of an index. It is not a refinement proof of Python. The completeness
and scope flags require independent warrants. Compare
[identity evidence](../book/III/25-settlement.md) for the separate
obligation to test the asserted identity.
