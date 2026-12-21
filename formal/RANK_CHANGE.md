# RANK-CHANGE-001 · Position and magnitude

A favorable rank change is not a demonstrated increase in a subject's
score. Even with a fixed cohort, another subject can decline more. A
superior peer can leave the roster without any change in the focal score.
Conversely, a higher score can accompany a worse rank.

The Python report retains the before/after ranks on their supplied
rosters, the ranks restricted to common peer IDs using the already supplied
scores, and entrants and departures. Missing subject scores are not zero.
Numerical differences require a separately stipulated common score basis.
The common-peer comparison does not recompute a graph measure on an
induced graph. It is not an estimate of what removing a peer caused.
Even an unchanged roster is not a sufficient measurement warrant.

Lean defines competition rank on a finite list of natural-number peer
scores, proves positivity and the empty-peer case, and gives concrete
tie, falling-score, departing-peer, fixed-rank, and rising-score
counterexamples. The supplied lists are not claimed to be authenticated
or complete. Python permits negative integer scores as well; the Lean
counterexamples are already valid in the more restricted domain.

A relative rank can legitimately answer a positional question. The model
does not deny that question, nor does it require all comparisons to have
identical members. Report like-for-like scope separately from the full
snapshots; test distinct scenario interventions and score normalization
before interpreting a shift as causal, an absolute increase, or real-world
authority. This is not a calibration or validation of centrality.

Run `python3 -m unittest discover -s tests -p test_rank_change.py -v` and
`bash formal/check.sh`. Eight tests include all 2,304 pairs of 48 small
snapshots with a present subject, optional peers and tied scores.
