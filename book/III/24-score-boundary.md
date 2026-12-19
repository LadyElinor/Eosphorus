# XXIV · The same order, a different door

Two offices send Mara the same ranked list. In both she is first. The older
office records 82 points; the newer one records 72. The entrance requirement
is 80. The list is unchanged. The entrance is not.

If the council had asked only who stood first, both systems would have answered
correctly. If they had asked who qualified for the service, the answers would
have differed. Neither result could decide why 80 ought to be the requirement.
Every report should keep the question it actually answered attached to the
result it offers as evidence.

## A useful failed comparison

The pinned [TurboveClaw arithmetic isolation
script](https://github.com/LadyElinor/TurboveClaw/blob/efe29a184986cbf562a9847c2ac52a2990bfaca2/benchmarks/rabitq_poc/kernel_math_comparison.py)
provides a particularly good counterexample. It holds synthetic integer
lookup tables and codes fixed, then compares simulated accumulator arithmetic
against unbounded integer sums. At dimension 3072 and maximum lookup value
127, the simulated old unflushed x86 path disagrees with the reference on all
200 supplied vectors (maximum decoded score difference 1310.72). Its top-ten
set still agrees completely. The periodic-flush variants agree with the
reference in the tested cells, and the low-dimensional control does too.

The first agreement is not false merely because the second fails. It is a
rank-set observation, not a score identity. A threshold downstream may need
accurate magnitudes, and a new dataset may expose rank differences that the
synthetic draw did not. These are simulations of kernel arithmetic, not a
replayed production build on two architectures.

## The baseline that moved

The same repository retains a historical comparison plot and the script that
generates it. The script reads the directory used for current results as its
old baseline. At the historical parent revision, GloVe 2-bit recall@1 was
0.5053; the retained correction gives 0.5524. At the fixed inventory pin the
current result is 0.5637. Substituting the current result into the old
comparison reverses the apparent direction: +4.71 percentage points becomes
−1.13 points. The old plot remains a useful artifact of its moment. Its
generator no longer recovers that moment from today's inputs.

Comparison receipts therefore need the actual baseline bytes and revision,
not only the artifact being tested. Keep metric definition, candidate set,
unit, query population, environment and treatment attached to both sides.
Do not infer a universal performance claim from a selected set of latency
medians or a fixed retrieval metric; preserve the cases in which the
alternative wins.

## The decision is another question

Ranking can be all that is needed for one narrowly defined task, and it can
remain excellent despite absolute score error. A threshold can legitimately
move when the scoring scale is deliberately changed. That change must be
announced, defended and tested against people and outcomes, not inferred from
ordering. A common order at one moment is also not evidence that future scores
will have a common translation or that an unseen person's eligibility is safe.

The [formal argument](../../formal/SCORE_BOUNDARY.md) proves that a common
integer translation preserves weak order, and that shifting a threshold with
that translation preserves the threshold test. It also shows that agreement
at every integer threshold fixes the scores, whereas agreement in ordering
does not. These are consequences of the definitions, not a proof of the
values or conditions a council ought to use.

[Try the two identical lists](../../cases/same-order.md). The important
question is what changed for those on the list, not whether all their places
in it were preserved.

## The restriction that disappeared

A retrieval service may correctly return the highest-ranked records permitted
by the restriction it actually applied, yet apply a different restriction from
the one its caller intended. The pinned TurboveClaw Agno adapter documents
that structured list filters are ignored, and its implementation returns
`None` for these (unfiltered search). Its dictionary filter has separate
semantics. The core stable-ID allowlist, by contrast, validates supplied IDs.
Compatibility with an upstream interface can explain a permissive fallback;
it cannot authorize disclosure of records that the caller had no right to see.
For an access-control use, an unsupported restriction must stop the selection
rather than silently become no restriction. An explicitly unrestricted
search is a separate, warranted decision.

Likewise the adapter saves its index and document mapping in two files.
Each can carry the expected format and IDs while referring to different
generations of a collection. Bind the pair to one verified revision and
verify the records against the authorized scope before using the results.
A reader of one file cannot certify the other. This is a proposed safeguard,
not evidence that a disclosure or interrupted save occurred.

[The second comparison](../../integration/notes/TURBO-002.md) records
the source details, and the [formal argument](../../formal/SCORE_BOUNDARY.md)
separates the effective and intended restrictions.

## The comparison must be capable of failing for the right reason

A test of recognition cannot distinguish two subjects if the two supposed
subjects are actually the same stimulus. In the pinned retrieval tests,
one deterministic generator starts its xorshift state at zero for two
experiments. Zero is a fixed point, so its 200 nominal database rows are
identical. The example is a defect in the test fixture, not evidence of
a deployed system's accuracy or failure. Other tests use nonzero seeds.

Check the realized population, not only its requested size: count distinct
inputs, hold out genuinely different evidence, and test the alternate
execution path against an independent reference. A passing range check
cannot show that a replacement has reached a cache; repeated IDs cannot
establish that different records were actually compared. An older reader
may legitimately recover less information, but a successful reopen must
not be promoted into full fidelity. See [the final retrieval review](../../integration/notes/TURBO-003.md).

## Who divided the reading?

Two reviewers can each inspect one designated paragraph and yet read
different amounts of text. They might spend the same number of charged
visits, neither the same amount of time nor the same amount of effort.
Keep this distinction visible when comparing two ways to locate
evidence. A repeat visit may cost something without supplying another
item of evidence.

There is also a difficulty with the unit of success. Imagine six
designated pieces of information. The first reader finds three of
them; the second finds the other three. Bundle the first three into
one passage and leave the others as separate passages. The second
reader now has three target hits to the first reader's one. Exchange
the segmentation and the ranking reverses without changing the
information each reader encounters. The two layouts need not have the
same visit budgets.

This does not discredit passage retrieval as an interface test. A study
with an announced common corpus, frozen targets and equal charged
visits can answer a narrow question about that interface. To compare
answerability across editions or forms of evidence, also report the
partition, distinct underlying content and origins where relevant,
realized visits including repeats, length or measured resource costs,
and which necessary propositions the reader actually supported.
Do not substitute length for human effort or a target hit for
understanding; independent scoring and unfamiliar cases remain useful.

[Try the partition exercise](../../cases/passage-partition.md).
[The finite model](../../formal/PASSAGE_ACCOUNTING.md) proves the
ranking reversal without asserting any real system's performance.

## A missed target and a missing answer

A reader may find the passage the editor designated and still miss
its limitation. Another may miss that passage and find a different
complete route to the narrow answer. The two achievements need
separate receipts.

Try [the other route](../../cases/the-other-route.md). Preserve the
fixed retrieval score, the evidence actually inspected, the
predeclared sufficient routes and the independently judged answer.
Require every component of a conjunctive route. Do not count
alternative routes as new independent witnesses. A fixed target
gives a stable and economical comparison; broadening it after
seeing the results risks rewarding hindsight. Retain the original
score and separately label any blinded adjudication of unexpected
evidence. The [finite model](../../formal/EVIDENCE_ALTERNATIVES.md)
accounts for supplied routes; it cannot decide their adequacy.

*A missed passage is not always a missed truth; a found passage
is not yet an understood one.*
