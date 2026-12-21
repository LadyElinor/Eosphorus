# ROLE-FILTER-001 — the directory and the dated record

An exclusive display category serves navigation. A scoped role query
serves a different question. Suppose two bodies of records, a release
and an explicitly separate supplement, each may contain a staff or
partner role observation for a supplied person ID. An illustrative
navigation rule gives the partner category priority over staff.

A person with a staff observation only in the supplement appears in
the same staff category as one with a staff observation in the
release. A person with both a staff observation in the release and a
partner observation elsewhere appears under partner. Neither the
presence nor absence of the staff display category answers the release
query. The Lean impossibility result applies to any function of this
display alone under the stated rule.

A person-level classification can be useful, including when a
supplement corrects an uncertain role. Keep the row's source and
effective time, the multi-valued observed roles, and the display rule.
For a role count query the specified source roster directly, deduplicating
only supplied canonical identifiers. These identifiers, scopes and
recorded observations are assumptions; no identity resolution, validity
of the observation, role continuity, misconduct or total population
coverage follows. A zero in a scoped record query is not proof of
absence outside the retained records.

This is a fictional minimal two-role model, not a claim that any
particular directory implements this exact policy.

- [Python](../role_filter.py) — scoped record lookup and display.
- [Regression](../tests/test_role_filter.py) — five tests, including all
  sixteen combinations of two roles and two source scopes.
- [Lean](RoleFilter.lean) — six named consequences of the stated model.
