# STACK-001 · receipts that change their subject

**Checkpoint:** 17 December 2026  
**Starting Eosphorus `main`:** `516bacdf7b9f245e8258d198f65bdd87d308f791`  
**Public source paths fully read:** 61  
**Linked versions, public sites and accessible conversations reviewed here:** 0 / 0 / 0

## Exact public scope

| Source | Fixed revision | Inventory positions | Exact path locator |
| --- | --- | --- | --- |
| TrustworthyAgentStack | [`9ff00cbf01dae38cfcfcd4dac9b75d4c16602d48`](https://github.com/LadyElinor/TrustworthyAgentStack/tree/9ff00cbf01dae38cfcfcd4dac9b75d4c16602d48) | 1–10, 13–31 | `README.md` through `docs/VITA_M1_1_SPEC.md`; `examples/minimal_mcp_agent/cer_emitter.py` through `tests/test_vita_m1_1.py` |
| meaning-assay | [`86a64705f8d3b96c94f3923a7f1258f2c6ef34e4`](https://github.com/LadyElinor/meaning-assay/tree/86a64705f8d3b96c94f3923a7f1258f2c6ef34e4) | 1–32 | `README.md` through `tests/test_report.py` |

TrustworthyAgentStack positions 11–12 remain credited only to MAP-001; this
checkpoint does not count them again. Both source checkouts matched the tree
objects at the recorded revisions and were clean. All reproduction work ran
from temporary archived copies, leaving the source repositories untouched.
No workflow run or commit status was attached to either exact source pin.

## Reproduction receipts

The host provided Python 3.12.16 and Node 24.24.0. Bare Python did not include
pytest. A fresh temporary virtual environment with pytest 9.2.0 produced:

- TrustworthyAgentStack: 32 tests passed in 0.41 seconds; its direct integration
  validator accepted eleven records with zero reported violations; the Node
  canonicalization check passed both supplied vectors.
- meaning-assay: 50 tests passed in 0.12 seconds; the Kor/Trinity example
  reported significance preserved and warrant inverted, and its internal
  receipt verification passed.
- A meaning-assay wheel built and installed in a second fresh environment; the
  installed `run attest` and `pair kor trinity` commands succeeded. The
  ephemeral wheel was named `meaning_assay-0.1.0-py3-none-any.whl` and observed
  with SHA-256 `38144a12e51717cd7ec753182175cc27e8cba3a11d6ed8fb5883b2b4f8047088`.

These results establish behavior of the tested source copies and one temporary
installed artifact under the recorded environments. They do not authenticate
the revisions, retain the wheel as a release artifact or validate a moral
judgment. TrustworthyAgentStack's project metadata does not declare the test
runner; the runner was supplied separately.

## Counterexamples and retained limits

### A role label is not an independent path

The agent-stack demo emits candidate, confirmation and verification records in
one process. Replacing the verifier label with the candidate producer's label,
then recomputing the documented demo HMAC, still passed validation. This is not
a defect in its stated use as a runnable minimal message-flow demonstration.
It is a boundary on the stronger phrase “independent verifier”: stage names and
ordering do not establish separation of actor, host or evidence path.

### Payload integrity does not bind the envelope

The stack's digest and demo HMAC cover the payload, not the envelope's run ID,
record type or export time. Changing run ID and timestamp while leaving the
payload, hash and signature intact still validated. Payload modification is
detected, and the project expressly describes its HMAC and static secret as a
demo rather than production key management. The warranted correction is to
name the covered projection; payload integrity does not bind the uncommitted
context.

### A confirmation needs a fitted object

An escalated step remained satisfied after its confirmation was given an
unrelated scope and the optional requested gate, action and target fields were
removed. A confirmation Boolean says that something was confirmed. It cannot
authorize this act unless the relation to the gate, action and target is
present and checked.

The stack's warrant-assay record similarly checks that two SHA fields look
like 64-character strings but does not resolve a receipt or recompute its
record hash. VITA adds useful typed evidence, chained receipts, plurality and a
corrective halt, but the implementation does not include its stored mission in
the receipt input or hash and permits caller-supplied observations to receive
an `OBSERVED` behavioral-fact label. These mechanisms warrant structural
testing, not authenticated evidence or mission identity.

### A receipt can bind a scoring core and omit the interpretation

meaning-assay's receipt fingerprint covers score-bearing fields and aggregate
outputs. It omits the case summary, full citation locators and interpretive
notes; its lensbook digest omits questions, theses, figures and function
rationales. Changing an interpretive note and case summary left the receipt
unchanged. Changing a tradition's function rationale left the lensbook digest
unchanged. The narrower digest can usefully stabilize the scoring core. It
does not warrant the README's broader suggestion that any input drift is
bound, nor does it identify the full source basis.

The bridge also accepts a council output whose `case_key` names another case.
Its warrant-assay record does not retain the council case key or verdict even
though the verdict affects reconciliation. An assurance helper accepts any
nonempty receipt URI, including `not-a-receipt`. These are deterministic
illustrations, not institutional authorization. The authored Kor/Trinity
readings and eleven small scenario cases have no proposition-level source
locators or independent adjudicated labels, so no historical or moral claim is
imported from them.

### Internal chains are not complete-history witnesses

The assay ledger detects changes and broken internal links. Removing its last
entry leaves a valid shorter chain unless an external anchor commits to the
expected head or length. The documentation's claim that removing an entry
breaks the chain therefore outruns suffix truncation. This repeats an existing
Eosphorus boundary: local hash linkage warrants internal consistency, not
authenticated completeness.

## Warranted integration

Book III, Chapters XII and XVIII now distinguish payload integrity from
envelope, proposition and context binding. Chapter XVIII also states why a
verifier label is not evidence of an independent production path, and why a
confirmation must bind its gate, action and target. The existing-file exercise
adds a fictional travelling confirmation. Python and Lean models make these
requirements conjunctions so that removing any premise yields a visible
counterexample. They verify only the stated logic; they do not inspect a real
signature, identity, receipt, approval or institution.

## Open questions

- Which context fields are decisive for each receipt kind, and who may defend
  or revise that projection without making all receipts unmanageably broad?
- What evidence of process, host, control or custody is sufficient to establish
  useful verifier independence while protecting anonymous reviewers?
- Should approval binding require an exact gate/action/target match, or a
  typed delegation relation that can be challenged and revoked?
- How should a receipt bind large or private source locators without publishing
  restricted material or making future access look guaranteed?
- Can an externally anchored length or head commitment prevent suffix
  truncation without implying that the committed history is true?
- Can independent readers distinguish the scoring-core warrant from the
  interpretive claims without being trained by this project's authors?

Independent human review remains necessary for proposition fit, the
sufficiency of the new article, usability costs and any real institutional
application.

## Eosphorus validation

`integration/progress.py` accepted all ranges and reported 31 snapshots,
3,042 paths, 1,161 read, zero excluded, zero blocked and 1,881 open. The local
unit suite produced 80 passes. `inquiry.py` and `corroboration_scope.py` passed
their direct examples. Lean is not installed in this workspace, so
`formal/check.sh` stopped at `lean: command not found`; the Lean files require
the branch's hosted proof job before integration. No local result is reported
for those proofs. Branch [run
183](https://github.com/LadyElinor/Eosphorus/actions/runs/50129262247) passed both
jobs at commit `bb20315`: all 80 Python tests, the two direct examples and the
complete pinned Lean 4.19 suite under warnings as errors. The five new named
Lean results printed their axiom dependencies and the formal checker completed
successfully. GitHub's comparison against the recorded starting revision
showed one commit, no divergence and exactly the twelve intended changed
paths. This later note-only commit must pass the same jobs before `main` moves.

## Next exact checkpoint

**CER-001 · fifty-four open paths.** At [CER-Telemetry
`31d3eb7`](https://github.com/LadyElinor/CER-Telemetry/tree/31d3eb7a52e7916736f764dfda13328d0cfd8902),
read open positions 2, 4–12, 14–31 and 33–58: exactly `.gitignore`,
`CER_CONTRIBUTION_LOOP_v0.1.md` through
`assistant_tools/assistant_tools/verify_mcp_cer_ingest.py`,
`assistant_tools/assistant_tools/workflow_smoke.py` through `package-lock.json`,
and `queries/confirmation_compliance_violations_bounds.sql` through
`tools/cer-telemetry/stats.js`. Do not credit positions 1, 3, 13 or 32, which
were read in BA-002.

Trace receipt completeness, confirmation compliance, sanitization and export
claims through both JavaScript and Python implementations. Reproduce the
source at the pin. Test whether envelope identity, actor separation, ledger
completeness and approval fit are checked or merely represented. Preserve
operational telemetry utility separately from any claim that the events,
actors or judgments are independently authenticated.
