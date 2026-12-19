# The method and the help it receives

[ComparisonCells.lean](ComparisonCells.lean) models a two-by-two table of
supplied integer scores: reference or candidate method, with or without an
additional aid. The diagonal changes both factors. The two decomposition
identities and the interaction identity concern observed differences, not
estimated causal effects. Two concrete tables have identical diagonal
observations and opposite method differences at each fixed aid level.

[Python](../comparison_cells.py) requires matched supplied base-packet,
rubric and charged-budget identifiers, legal scores and at most one row per
cell. It returns an unknown contrast when either endpoint is absent, rather
than treating a missing score as zero. The aid itself must be defined,
recorded and held constant across the methods at each level; the checker
does not verify that fact, semantic equality of inputs, independence of
evaluation, comparable actual costs, representativeness or causal
identification. A matched aid may still interact with a method. Repeated
runs, blinded adjudication, balanced assignments and a predeclared analysis
are necessary for many empirical comparisons. If the object of evaluation
is the whole assisted workflow, the diagonal may be the intended contrast;
name that estimand instead of attributing the change to the method alone.

Run `python3 -m unittest discover -s tests -p test_comparison_cells.py` and
`bash formal/check.sh` from root. See [invented case](../cases/the-extra-note.md).
