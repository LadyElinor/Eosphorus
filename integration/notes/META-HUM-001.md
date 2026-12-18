# META-HUM-001 · a control must remember its own beginning

**Sources.** Hummingbird
[`a33feb4b9ad78c5ac944f7be6da6efdf2d77f69c`](https://github.com/LadyElinor/Hummingbird/tree/a33feb4b9ad78c5ac944f7be6da6efdf2d77f69c),
tree `1b19cba37e644733266742c9b6f7291328992784`, and Metanoia
[`1c555b4fcb18eb5fc715ef86b80e970a92bb0f35`](https://github.com/LadyElinor/Metanoia/tree/1c555b4fcb18eb5fc715ef86b80e970a92bb0f35),
tree `6aa726837b51d11d636c16c8d81fcd7573ba5fc4`. Both detached source
checkouts were clean before and after review. No source file was changed.

**Coverage.** Fully read **eighty paths, 460,860 bytes**: all twelve
Hummingbird paths, positions **1–12** (33,379 bytes), and Metanoia's sixty-eight
open paths, positions **1–52, 60–61 and 65–78** (427,481 bytes). Metanoia
positions 53–59 and 62–64 remain credited only to MAP-001; they were not
recounted here. Reading credit means whole-file inspection, not acceptance.

No linked branch, release, public site or accessible conversation was inspected
or counted in this checkpoint. Private materials and locators remain outside
GitHub.

## Metanoia preserves distinctions its deployment has not yet earned

Metanoia repeatedly and correctly distinguishes configuration from
enforcement, a trace from an accepted receipt, role separation from
independence and mock or local results from deployed controls. Its trusted
workflow reads proposed policy as inert data from the PR head while executing
the verifier from the protected default branch. Its differential checker
detects many self-authorizing changes, evidence is bound to subject SHA and
producer, unsigned receipts fail closed, and unknown independence dimensions
do not pass. The exact pinned archive passes **121 tests with one deliberate
placeholder skip**.

The skip matters. CODEOWNERS and the human root still contain explicit
placeholders, signing is disabled and the repository does not establish that
the required external ruleset, producer binding or protected environment is
live. The source calls itself a prototype and says these controls remain
deployment work. Eosphorus therefore retains Metanoia's separation of
declaration, local checking and external enforcement rather than treating a
green suite as hosted authority.

The operational PR constructor also leaves `context_distinct` and
`process_distinct` unknown. The verifier evaluates unknown as false. The
current happy-path CLI test consequently expects a normal scoped merge with
review and test evidence to be denied for unmet independence. This is honest
fail-closed behavior, but it is not a demonstrated usable merge path.

## A time-to-live renewed whenever asked does not expire

`find_grant` stamps `Budget.issued_at` with the verifier's current evaluation
time. The normal `verify` call obtains the grant and checks it with that same
time. Repeating evaluation later creates a newly stamped budget. A direct
reproduction found an old manually constructed grant expired after 99,000
seconds, while the same policy lookup at the late query returned a fresh grant
with no expiry violation. The TTL test exercises the former construction; the
operational path uses the latter.

Similarly, `max_operations` compares only the operation count inside one
request. No cumulative usage state is supplied to or returned by the verifier.
Two separate one-operation requests each pass a one-operation cap when all
other premises hold. This may be acceptable if policy lookup is intentionally
issuing a new grant for every independently authorized transition, but then
the fields describe a per-request limit and evaluation-local clock, not the
duration and cumulative budget described in the authority documentation.

Eosphorus now gives the issue time and cumulative use their own supplied state.
`BudgetContinuity.lean` proves that query-time refresh is always live, a fixed
grant expires, two checks from zero can exceed the cap, and carrying use
forward blocks the second full-cap request. The companion Python model and
five tests exercise the same boundaries. These are implementation obligations,
not proof that any grant is legitimate or that a real counter is durable.

## A register can declare more surfaces than its checker sees

Metanoia's constitutional register names `attest/**`, workflows, CODEOWNERS,
attestation schemas and other policy surfaces. `check-surfaces`, however,
iterates six narrower glob families. It reports **23 policy surfaces declared
and registered** without reading verifier Python, workflow YAML, CODEOWNERS or
the receipt JSON Schema. The test establishes consistency for its enumerated
set, not completeness of the register it cites. Eosphorus already formalizes
this boundary: declared closure does not imply exact inventory or semantic
adequacy. No duplicate theorem was added.

## Hummingbird's mock review is not yet a runnable burn control

Hummingbird's README is candid: the grammar engine, FP8 reference and
human-keyed golden pool remain external blockers, while the committed golden
set and response bundle are mock artifacts. The mock responses reproduce the
mock keys and the default thresholds are source-local choices. A passing mock
grade would test the grader and fixture agreement, not qualify a real reviewer.

At the exact pin, the committed source lives under `qualkit/`, but all three
test modules import or execute `tools/...`. Disposable archive execution ran
three modules: two failed to import `tools`, and the mock end-to-end test failed
because `tools/colibri_review_grader.py` does not exist. Result: **one failure,
two errors, zero passing modules**. This packaging mismatch prevents the
repository's current tests from supporting its README's test-coverage claim at
the inspected revision.

The draw/burn ledger also exposes lifecycle gaps:

- “append” rewrites the complete JSON ledger; no hash chain, signature or
  append-only storage primitive is checked;
- the supplied `h_pool` seeds the draw but is not recomputed from the cases;
- pending cases from an invalidated administration remain reserved because
  the availability union does not exclude invalidated indices;
- transmission checks only for any prior pending event, so it remains allowed
  after invalidation and repeated transmission appends duplicate `BURNED`
  events;
- draw output is written before ledger reservations, leaving a non-atomic
  crash boundary.

A disposable two-case replay confirmed that invalidation left one case pending,
then accepted two burn events for that case after invalidation. The strongest
objection is that the repository is a local QualKit scaffold, not a claimed
transactional service. That narrows the conclusion but does not supply the
missing terminal semantics. Eosphorus's reservation guide and Book III hearing
now ask whether invalidation releases, burns or forbids a pending case and
require later transmission to be idempotent.

## Reproduction and destination checks

```text
Metanoia archive: python -m pytest -q <archive>
121 passed, 1 skipped

Metanoia: python -m attest.cli check-surfaces
OK  23 policy surfaces declared and registered.

Hummingbird archive: python -m unittest discover -s tests -v
FAILED (failures=1, errors=2)

Hummingbird disposable invalidation/transmission replay
pending after invalidation: 1; BURNED events after two transmissions: 2
```

On the integration branch, destination
[run 271](https://github.com/LadyElinor/Eosphorus/actions/runs/50317782406)
passed both hosted jobs at code commit
`ca5607d684540476ae6f02776d649f97eb0bd4b1`. The examples job passed all
192 Python tests and the inquiry replay. The formal job installed Lean 4.19.0,
compiled the complete formal suite (including the four new results and eight
boundary examples), and passed the repository's axiom and `sorry` checks. An
earlier branch run exposed an import-order error and was not accepted; the
cited code commit fixes it. The verification-receipt commit that records these
results must itself pass both jobs before the branch may advance `main`.

## Unresolved questions

1. Does Metanoia intend each verification to issue a new grant, or should a
   stable grant issue time and cumulative usage survive retries and restarts?
2. Which externally observed event can warrant `context_distinct` and
   `process_distinct` without accepting a claimant's assertion?
3. Are GitHub rulesets, producer-bound checks, real CODEOWNERS and the protected
   environment active in any separate deployment version?
4. Should the policy-surface checker enumerate the register and then prove
   every named glob was inspected, rather than maintaining a second list?
5. What canonical byte representation binds Hummingbird's pool cases to
   `h_pool`, and who controls that commitment?
6. Does invalidation release pending cases, burn them, or prohibit both reuse
   and transmission? What durable event closes each reservation?
7. Should duplicate case identifiers, repeated burn events and partially
   written draw/ledger state be rejected transactionally?
8. What independent, human-keyed golden set and external grammar/FP8 evidence
   would justify moving from mock grader conformance to reviewer qualification?

## Next checkpoint

**NLP-001.** At this checkpoint the fixed inventory contains 2,380 read and
662 open paths. Next inspect the eighty Noether-Lefschetz-Pilot candidates
selected by `integration/progress.py --repo Noether-Lefschetz-Pilot --batch 80
--prefer tests --prefer CERTIFICATION --prefer README` at
[`a92560a`](https://github.com/LadyElinor/Noether-Lefschetz-Pilot/tree/a92560ab7df698a7713e8a268abc6a4fa302e67d):
positions **1–13, 15–80 and 224**. Preserve MAP-001's completed
positions 14 and 105. Trace the stated certification gap through deterministic
receipts, positive and negative controls and the distinction between a
computational screen and a geometric theorem. Record linked revisions,
releases, sites and accessible conversations separately; no default-branch
path count can close unknown archives.
