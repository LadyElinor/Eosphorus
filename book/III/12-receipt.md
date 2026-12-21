# XII · A receipt must bind what mattered

> A receipt that forgets the deciding field remembers too little.

The laboratory's report carried a configuration hash. That sounded like an answer to Mara's question: could another person reproduce the result?

The hash was real. Its input was not adequate. The procedure retained the names of the outer sections and omitted settings nested inside them. Change a threshold or a budget and the reported configuration digest could remain the same.

A receipt can fail in at least four different ways.

| Gate | Question |
| --- | --- |
| Shape | Does the record have the required fields and types? |
| Commitment | Would a change to a decisive input change what the receipt commits to? |
| Resolution | Can a reviewer obtain the cited input, program and output? |
| Fit | Did the evidence observe the population, environment and proposition named in the conclusion? |

Passing one gate does not silently pass the next. A schema can reject malformed rows without authenticating their values. A digest can faithfully commit to an incomplete projection. A path can be well formed while the file is absent. A reproducible simulation can test software without measuring a bus in service.

Nor does a complete parameter digest prove that every covered value entered
the executed model. Commitment asks what the receipt remembers. Influence asks
what the operation used. A receipt can change when a declared dial changes
even while an adapter selects the same fixed model and ignores the dial. The
[parameter-binding chapter](20-parameter-binding.md) keeps those questions
separate.

## The denominator has custody too

A dashboard can report perfect completeness over every receipt row it found
while omitting a step that produced no receipt row. The average is then correct
for the observed table and incomplete for the expected process. Before calling
a ledger complete, name the expected population independently of the rows whose
presence is being tested. Count absent expected rows as missing or unknown;
do not let their absence remove them from the denominator.

Field counts need the same discipline. A caller's assertion that three of two
fields were present is not evidence of super-completeness. Check the actual
field identities against a versioned expectation and reject impossible counts.
This does not prove that the values are truthful. It prevents a declared
numerator from becoming its own inspection.

Nor does a valid digest bind fields it never covered. If the signature covers
only the payload, an altered run identifier, timestamp, record type or case key
may leave it valid. If the receipt omits source locators and interpretive notes,
it may identify the scoring core while forgetting the reading that supplied
the score. Name the projection exactly. Payload integrity is not envelope
integrity, and neither alone establishes proposition fit.

## A chain head is not a chain archive

A current receipt may contain the digest of the receipt it replaced. That
link is useful: if the predecessor is later supplied, a reviewer can test the
relation. It does not make the predecessor available. Keeping only the latest
object while overwriting the earlier one preserves a chain head, not the
history needed to traverse the chain.

The pinned Fidelis workspace makes this distinction concrete. Its eight
current import receipts all recompute to their own stated digest, and all
eight name a predecessor digest. None of those predecessor digests resolves
to another object in the retained receipt directory. The import script writes
one current receipt per component and replaces that component's earlier file.
The profile verifier checks the current digest and the syntax of the previous
digest; it does not require the predecessor object.

That is not evidence that the predecessors never existed. They may survive in
Git history, another archive or a release packet. The correction is narrower:
a current, self-consistent receipt can support the present import boundary,
while historical review remains unresolved until the named predecessors are
retained or recoverable under an explicit custody rule.

## One version number can name incompatible readers

The same imported stack has two CER contracts labeled `0.1`. Its unsigned
bridge envelope admits three record types. Its signed event envelope admits a
different event family. More narrowly, the event emitter always writes
`canonical_json_version`, while the closed event JSON Schema neither declares
nor permits that field. The Python ingester requires the field, but validates
its own rule rather than loading the JSON Schema. Thus an emitted record can
pass the ingester and fail the nominal closed schema without either reader
malfunctioning relative to its own code.

A version string is not a contract identity when several incompatible field
sets or validators share it. Bind a receipt to the exact schema bytes and
reader, preserve which path was exercised and do not describe successful
self-validation as cross-contract conformance.

## A source receipt is not an artifact receipt

At the inspected Unfinished Commonwealth pin, the direct checkout ran 589
tests successfully, with two declared skips. Its four package-verification
jobs nevertheless failed. The built source archive included
`tests/test_continuity_review.py`, whose import requires
`examples/continuity_review.py`, but omitted that example module. The package
script checks a long list of expected members and then runs the included
verification script; its list does not name the missing module. The resulting
failure is exact and narrow: the source tree's behavioral result does not
warrant the distributable artifact at that pin.

The converse shortcut would also be unsafe. An installed smoke test can show
that one packaged path works without proving that the source history is
authentic, every optional path is present, or a real deployment satisfies its
operational conditions. Record the layer tested:

| Receipt | What it can settle |
| --- | --- |
| Source-tree check | Behavior of the tested checkout under the recorded environment |
| Membership check | Presence of named artifact members |
| Dependency-closure check | Presence of declared dependencies of included consumers |
| Clean-install check | Behavior reached from the built artifact, outside the source tree |

The executable model now reports missing declared dependencies. Its Lean
counterexample ships a consumer while omitting what that consumer requires.
Both checks take the dependency relation as an input. They cannot discover an
undeclared dynamic import, authenticate a build, or repair the source project.

## A filename is a promise, not a witness

The pinned lunar-rover workshop contains a useful but incomplete handoff. Its
committed export receipt names parameter, URDF and STEP digests, a source
revision and a byte total. The retained artifacts are present and nonempty.
Yet fresh digests at the pinned revision disagree with all three declared
digests, the two exported files total 148,996 rather than 152,400 bytes, and
the receipt names an older revision. The receipt checker reaches the changed
parameter digest, but does not recompute either artifact digest, compare the
declared revision with the checkout or reconcile the declared size.

Format supplies a separate boundary. The export is named `ap242`, while its
own STEP header declares AP214. The source carefully calls AP242 a
tool-dependent target in one macro, but the design and handoff surfaces also
describe an AP242 bundle. A filename and an intended target are not parser
observations. The retained FreeCAD file is likewise a valuable seed scaffold:
it contains five simple seed boxes and no spreadsheet expressions or
PartDesign body. The URDF expressly remains a four-link placeholder. Correct
identity would not promote either artifact into finished geometry.

The strongest defense is important. The workflow regenerates a receipt before
checking it, so a CI artifact can describe the current run even when the
committed handoff is stale. That does not repair the committed receipt, and
the current checker would still accept declared artifact digests without
comparing them to the bytes. Preserve both facts.

Require four independent bindings before using an artifact receipt as an
identity warrant:

| Binding | Minimum comparison |
| --- | --- |
| Payload | Declared digest against retained bytes |
| Format | Declared format against a parser observation |
| Revision | Declared source revision against the producing checkout |
| Bundle | Declared members and sizes against the retained set |

These checks still do not establish correct geometry, adequate tolerances,
load capacity or safety. The source's red-team report properly leaves the
physical model open. Its current summary should also be read with its later
qualification: gravity now enters an explicit load boundary, but that repair
does not close the load path or validate the model. A declared gate with free
gain and preload knobs is evidence about that toy model, not a lunar safety
certificate.

The [labeled-crate exercise](../../cases/labeled-crate.md), [Python
checks](../../artifact_binding.py) and [Lean
boundary](../../formal/ARTIFACT_BINDING.md) make the identity distinction
executable. They take the digest, format and revision observations as inputs;
they do not parse or authenticate the source artifacts.

The Fidelis SOPHRON import supplies a concrete form of that boundary. Its
package normalization removed `pino-pretty` as apparently unexercised, but the
retained logger still names that transport and the retained adapter requests
pretty logging. In a disposable replay, forty-two of forty-three Node tests
passed; the adapter test failed at logger construction because the transport
could not be resolved. The normalized alignment-evaluation replay was stable,
and five available Python gates passed while ten missing-fixture gates were
reported as advisory skips. Those successful results remain evidence for their
own paths. They do not close the consumer's dependency graph.

The same replay found no ESLint configuration, so an installed lint command
failed before checking the files. “Dependency removed,” “test suite mostly
green,” “deterministic example,” and “enforced lint gate” are four different
claims. A release receipt must preserve the distinctions, including the exact
failure, rather than averaging them into a maturity label.

## The manifest cannot carry the boxes

A public package can contain a digest for an artifact that it does not contain.
The digest may be an excellent recovery locator. It is not the payload. At the
inspected CTMU-F pin, the tree has seven files. Its manifest names nineteen:
four present payloads match their digests and fifteen reproduction or
provenance payloads are absent. The PDF and TeX manuscripts in the tree are not
listed in that manifest. The README nevertheless describes the missing
reproduction directories as package contents.

This corrects the available warrant without deciding the mathematics. The two
manuscript lines describe an exact finite construction, distinguish it from
empirical support for CTMU and state serious limits: unrestricted utilities
can reproduce any positive target law, the global tilt changes the initial
distribution, the construction favors stasis and its finite-horizon policy is
not generally consistent under extension. Those are inspectable arguments.
The advertised 26-test rerun and supplementary calculations are not executable
from this pinned public tree because their named programs, inputs and logs are
missing.

Record the distinction:

| State | Warranted statement |
| --- | --- |
| Name only | A locator or expected member has been declared. |
| Available | The payload can be obtained at the recorded boundary. |
| Digest-matched | Supplied bytes match the supplied identifier. |
| Executed | A named command ran in a recorded environment. |
| Interpreted | The result bears on the proposition actually asked. |

None of the lower rows follows merely from the one above it. “Missing here”
also does not mean “never existed.” It means that a present reader cannot use
this deposit as the claimed reproduction package.

## A successful day may not test the failure door

An empty exception list can pass every check quantified over the exceptions.
That is useful evidence that the ordinary run produced none. It is no evidence
that a future exception will have the fields, status and evidence needed by
the downstream reader.

The inspected ERBA pin makes both sides visible. Its 720-cell scaffold dry run
records 720 completions and no non-completions. An early schema is explicitly a
proposal “not yet adopted by any harness”; it is incompatible with the later
emitter. A registered v1 schema elsewhere in the same pin changes the record
shape and accepts constructed timeout, rate-limit, adapter and harness failure
records from that emitter. The direct positive controls settle a boundary the
success-only run could not. They do not turn the dry run into real-model
evidence: ERBA itself says that no real model cells have run.

Bind a record to the exact reader that will consume it. Preserve the earlier
proposal as history, not as the live gate. Then inject at least one expected
failure before claiming that “never silently drop” is an exercised property.
The [manifest exercise](../../cases/manifest-without-boxes.md) and [formal
boundary](../../formal/ARTIFACT_ADMISSION.md) keep availability, admission and
path coverage separate.

## A seal is an act

A protocol can be ready for registration without being registered. Internal
hashes answer whether supplied files changed. They do not by themselves create
an external, time-ordered record that binds the protocol before anyone sees
the outcomes. A blank registration identifier is not a weaker spelling of a
completed one.

The inspected ERBA bundle makes the sequence unusually clear. Its freeze
manifest says `REGISTRATION_READY_NOT_EXTERNALLY_TIMESTAMPED`; its model-run
template leaves the registration identifier, model, provider, settings,
budgets and harness digests unfilled; and its provider adapter refuses to bind
a service until those items are frozen. The protocol describes 720 cells per
model configuration and a full analysis, but it reports no real-model data.
An older preregistration report calls the design “REGISTERED”; the later,
specific freeze boundary controls the present claim. Preserve the earlier
wording as history instead of silently rewriting it.

Execution is another boundary. A scripted 720-cell replay can test structural
behavior while making no real-model call. A real run can also be incomplete
without having a defective completed row: one missing cell is enough. Retain
completed and non-completed cells in the same expected denominator. A timeout
that validates against the registered failure contract is evidence that the
failure door worked; it is not a successful scientific outcome, and it must
not disappear from the analysis.

The pinned public tree supplies a further caution. Its official seven-script
instrument suite passes, and its registration checksum file verifies all
twenty listed registration files. The top-level `reproduce.sh`, however,
requires two source archives and an `erba1_runner` directory absent from that
tree. The older completion-package checksum also fails against the current
top-level README while matching the historical package it described. These
are scope mismatches, not evidence that the underlying runs never occurred.
They mean the advertised top-level reproduction is not executable from this
public tree alone.

Use four verbs deliberately:

| Verb | Minimum supplied boundary |
| --- | --- |
| Prepared | The protocol bundle and internal commitments exist. |
| Registered | An external timestamp and identifier bind that bundle before outcome exposure. |
| Executed | A complete model manifest and retained ledger show which expected cells ran or failed. |
| Analyzed | The registered analysis was applied without silently changing the denominator or rule. |

The [envelope exercise](../../cases/sealed-tomorrow.md), [Python
checks](../../study_registration.py) and [Lean
boundary](../../formal/STUDY_REGISTRATION.md) preserve those distinctions.
They authenticate no registry, provider call or analysis. They show only why a
later state cannot be inferred from an earlier label.

## Agreement over nothing is not agreement about the work

A comparison can report zero disagreements because every compared field
matched. It can report the same number because there were no shared fields to
compare. Unless the consuming contract requires a positive minimum or an exact
field set, the two outcomes can look equally successful.

The pinned Noether-Lefschetz pilot supplies a direct example. Its Track A
receipt computes byte identity, text identity and mismatches among shared
summary keys. A mode that requires shared keys to match still succeeds when
the two inputs share zero tracked keys. A later optional minimum-key guard
correctly rejects that case. The guard has to be invoked, however; its presence
in the program does not strengthen a consumer that omits it. A clean replay
against two different project documents confirmed both outcomes: the
key-match-only command exited successfully over zero shared keys, while the
same comparison with a minimum of one failed.

The appropriate claim is therefore conditional: seven shared tracked fields
with no mismatches can establish equality of those seven reported fields. It
does not establish byte determinism, equality of omitted settings or identity
of the scientific procedure. **Agreement over nothing is not agreement about
the work.** A positive count is still insufficient when the consumer needs
particular fields: two artifacts can each supply seven tracked keys while both
omit the same decisive eighth. Name the exact required keys, require each in
both artifacts, and keep semantic equality distinct from full-output identity.

The remaining run ledger supplies the useful positive boundary. Two reruns of
the same random experiment are byte-identical in UTF-16. A third copy has the
same normalized text in UTF-8 and therefore different bytes. A semantic
receipt can legitimately accept the latter pair if encoding is outside its
claim and every named scientific field is present and equal. It must not call
that result byte reproducibility or allow an arbitrary minimum count to stand
in for the named contract.

## A seal cannot make tomorrow yesterday

A release label is also a field, not an intervention in time. The same pinned
pilot contains a repository directory labeled `v3-frozen-2026-02-26`. Its
manifest and result surface include artifacts named for March 19 through March
21 and receipt hardening attributed to that later interval. The initial Git
commit is timestamped February 26 and already contains those later-labeled
items. On the public record alone, those facts do not identify which clock,
filename convention or commit date describes an actual event. Git dates can be
rewritten, and numeral-bearing filenames can be identifiers rather than
contemporaneous timestamps. They do establish a narrower contradiction: the
bundle cannot serve as evidence of a contemporaneous pre-outcome freeze until
an independently ordered record resolves the chronology.

This does not require deleting the directory or accusing its authors of an
intent the record cannot establish. Preserve it as a historical bundle. Call
it registered or preregistered only if an external identifier binds the exact
admitted bytes before the relevant outcomes. A later observation does not
enter an earlier freeze merely because it carries the same label. **A seal
cannot make tomorrow yesterday.**

The scientific boundary is equally important. The release's positive
denominator was narrowed after detector development to two explicit
Weierstrass fixtures. Those fixtures are the same hard-coded reducible,
singular forms the exact-template detector recognizes. Its two-for-two result
is useful plumbing evidence. Repeating that fixed detector-fixture pair under
new seed labels does not create independent geometric sensitivity evidence.
The complete retained positive run makes the selection effect measurable: it
reports two hits among six elliptic controls, a rate of one third, and fails
the declared 0.8 gate. The mode-aligned scorer then counts only those two hits,
reports two of two and passes. No hit was repaired; four failed controls left
the denominator. **A passing gate cannot choose away its failed controls.**

The sentinel sequence is not an independent replication series. Seeds change,
and one random sentinel also reduces the conic bank, prime list and smoothness
sampling budget. Exact repeat pairs establish deterministic execution for
their fixed configuration. Changed configurations can explore robustness, but
their repeated zero template hits cannot be pooled as identical trials or
promoted beyond the detector's already narrow domain.

The pilot's canonical status document is more careful: it describes finite
heuristic screening and disclaims Picard-rank, full-smoothness and
Noether-Lefschetz certification. That narrower statement should control.

The executable receipt model and its Lean counterpart now separate two
conditions: a positive shared-key floor for semantic coverage, and a supplied
observation time no later than the supplied cutoff for chronological
admission. The strengthened receipt model also requires every named field in
both artifacts. The validation model preserves the originally supplied control
population before treating a reported pass as warranted. Neither model decides
which keys or controls matter, authenticates a clock or registry, or validates
the mathematics. Those remain evidence and human-review obligations.

## The current gate is not the historical decoder

A current verifier should fail closed when a receipt was created under an
older contract that omitted fields now required for acceptance. That rejection
answers a present-tense question: **may this exact record satisfy today's
gate?** It does not answer whether the old check ran, what its contract meant,
or whether the record should remain available for correction and history.

The inspected CORTAC tree makes the distinction concrete. Its preserved v0.1
assignment reports use a smaller certificate contract. The v0.2.2 verifier
accepts the exact current v2 fixture and rejects the old v1 fixture for its
version, field set, controller boundary and cross-check contract. That is the
right current behavior. The source also keeps the v1 results rather than
rewriting them to look current.

Two fresh wheels from the same pinned source supplied a second boundary. Their
archive SHA-256 values differed, while all 28 member names and member bytes
matched; only ZIP timestamps on six distribution-metadata entries differed.
For an installed payload comparison, the member identity may answer the useful
question. For an exact signed release or a byte-reproducibility claim, it does
not. State which identity the receipt requires.

A durable archive therefore keeps three judgments apart:

1. **current admissibility** under the exact active contract;
2. **historical reviewability** under a retained, identified old decoder; and
3. **migration** through an explicit transformation whose losses and new
   claims are reviewable.

Never promote an old receipt by changing its label. Never erase it merely
because the live gateway properly refuses it. Preservation does not certify
truth or revive authority; it preserves the possibility of accountable review.

## The thousand repetitions

The inspected SOPHRON-CER revision contains a tuned ledger of 1,200 parseable rows: forty test identifiers with thirty replicates each. Every row labels itself `sim`; every challenge identifier is `NONE`. The ledger is useful evidence about the shape and declared outputs of that synthetic campaign. It is not 1,200 independent field observations.

The same revision points to run logs that are not in its tree. Its advertised evidence pipeline calls several generators, ingesters, summaries, result tables and challenge directories absent from that revision. This may describe an incomplete export rather than nonexistent work. It still prevents an independent reader from reproducing the advertised pipeline from the pinned tree.

The strongest objection is important: an unavailable artifact may exist elsewhere, and a simulation can be the right instrument for a logical or software question. The correction is therefore not “missing means false” or “synthetic means worthless.” It is narrower:

> State the strongest claim the retained artifact can carry, and keep the unobserved step open.

## A receipt is a promise about comparison

To call two runs “the same configuration” is to say which differences do not matter. The answer depends on the claim. A rendering test may not need an API retry limit. A safety-budget result plainly depends on its threshold and budget policy. No universal digest can choose relevance for us; someone must defend the fields included in the commitment.

The [formal model](../../formal/COMMITMENT.md) calls a commitment adequate when equal receipts force equality of the settings relevant to its small question. A shallow commitment has a counterexample. A complete commitment works only because the model names both decisive settings. Neither theorem authenticates the inputs or establishes the truth of a result.

## A contract can preserve an assertion without proving it

The native Fidelis contracts make this boundary unusually plain. Their stated
role is neutral serialization, not substantive scoring or execution policy.
The mind-ontology receipt keeps probe mode, observations, an interpretation,
a causal-support label, provenance and an optional receipt reference in one
typed object. It correctly prevents a behavioral black-box receipt from
carrying white-box geometry or intervention observations.

That is a shape rule. A disposable construction at the pinned revision also
accepted an interventional receipt with empty identifiers, no observations,
no controls, unavailable provenance and no receipt reference while its two
labels said `reference_pattern_observed` and `independently_replicated`. The
object serialized successfully. This is not evidence that the package falsely
validated a study: its README expressly limits the package to observational
and serialization-oriented contracts. A neutral record type may need to
represent a disputed or unsupported assertion without endorsing it.

The duty falls on the consumer. Before the label travels as a warrant, bind it
to the observations, revisions, comparator, replication identities and
provenance required for that use. Preserve the original declaration even when
the gate refuses it; do not silently upgrade the declaration into evidence or
erase it from the record. The [research-promotion model](../../formal/RESEARCH_PROMOTION.md)
now makes the narrow implication explicit: its stronger supplied predicate
requires an empirical-observation field and an independent-replication field,
while a counterexample gives the replication label without the observation.
The proof authenticates neither field and does not define a complete scientific
standard.

## A closed file can still answer the wrong question

The inspected CORTAC package makes a useful boundary executable. Its OPR and
OPS fixtures expose eighteen and twenty-nine fixed structural controls. A
complete supplied record passes those controls. So does an OPS trace whose
reason is nonblank but explicitly irrelevant. The integration report therefore
says `SUPPLIED_TRACE_CONSISTENT` while also saying semantic assessment was not
performed. This is not a contradiction. The validator checks linkage, fields,
versions, controllers and the declared remedy chain; prose relevance remains a
separate judgment.

The same limit applies to the inventory. CORTAC's bounded triage can preserve a
new appeal that arrives after an earlier repair and before audit because the
new version is not silently covered by the old disposition. Protected reserves
and exact all-current-hold binding reduce starvation inside the supplied
roster. They do not establish that the roster includes every claimant or that
fabricated identifiers resist duplication.

The [closed-file exercise](../../cases/closed-file.md) keeps the strongest
objection: a deterministic structural validator should not be asked to discover
an unbounded world. Closed-world verification is valuable precisely because it
is reproducible. The constitutional work happens at the boundary: who may set
the inventory, which cutoff was authorized, how an omitted person can reopen
the file and who reviews whether a reason actually answers the objection.

## What the office owes when replay fails

Failure to replay need not end the inquiry. Record:

1. the exact artifact that is missing or uncommitted;
2. the claim that must be narrowed while it remains missing;
3. an owner and due time for recovery;
4. any provisional protection that does not pretend validation occurred; and
5. the event that will reopen decisions relying on the receipt.

This is the same discipline we applied to an unknown assessment. Humility is not a blank permission and not an excuse for indefinite delay. It is a bounded statement of what the available record can carry while someone remains answerable for the next step.

## A byte-identical move can change the program

Artifact identity does not end at content identity when behavior depends on
location. A relative import, token file, output directory or dynamic loader can
resolve differently after an unchanged file moves. The wrapper may find the
consumer while the consumer can no longer find what it expects.

This happened in the inspected Fidelis copy of CER-Telemetry. The monorepo
moved four legacy scripts byte-for-byte into `scripts/legacy-moltx/` and
updated its advertised wrapper, README, tag note and one receipt fixture. The
canonical wrapper then failed before network access because the moved script's
unchanged `./tools/...` import resolved below the new directory. The same
location shift also changes where that script looks for its token and writes
outputs. Four helper-level Node tests still passed. Those results are
compatible: they answer different questions.

The correction is not “never move a file.” Treat location-sensitive context as
part of the executable claim. Rebind the references or define a stable package
root, then test the advertised command from a clean built or packed artifact.
Keep source-tree helper tests, archive tests, installed-package tests and
deployed effects separate. The [relocated-entrypoint exercise](../../cases/relocated-entrypoint.md)
and the extended [commitment model](../../formal/COMMITMENT.md) make that small
boundary explicit.

[Try the missing log](../../cases/missing-log.md) · [Try the old green card](../../cases/old-green-card.md) · [Try the silent denominator](../../cases/silent-denominator.md) · [Try the relocated entrypoint](../../cases/relocated-entrypoint.md) · [Commitment boundary](../../formal/COMMITMENT.md) · [Contract-lineage boundary](../../formal/CONTRACT_LINEAGE.md) · [Telemetry boundary](../../formal/TELEMETRY_BOUNDS.md) · [Sources and limits](../../SOURCES.md#sophron-cer--measurement-assessment-and-receipts)


## The checked note and the displayed note

A program may provide a perfectly sound test for a narrow question while
its reporting path never asks that question. Imagine a dated personnel
annotation checked against a complete record of filing, person, office,
role and revision. A later display loads annotations independently, using
only the short filing label. Two incompatible notes can occupy the same
slot. The order of the input then determines which date the reader sees.

The defect is not evidence that the source records were false. It is a
gap between the check and the use: a passed test of the checker does not
establish that the displayed annotation passed it. Ask what body performed
the check, which exact object left that stage, and whether the consumer
uses that object. A trusted, uniquely normalized, bound upstream result can
make repeated validation unnecessary. A difference in identity or revision,
a missing annotation, or an unreconciled conflict cannot silently become
continuity of service.

Try [the note beside the wrong name](../../cases/unbound-annotation.md).
The [annotation boundary](../../formal/ANNOTATION_BINDING.md) proves that
the narrow selection gate accepts only a fully bound annotation with the
specified chronology and rejects two candidates for one short label in
either order. Its invented counterexample changes the emitted date without
changing the separate validator. It proves no real appointment, mandate
or institutional outcome.

## A verified label can name a changed source

A record may retain every byte while the material referred to by its
labels changes. Imagine a decision register that names a supporting note
by its short identifier. In one copy that note says the permit was
approved; in another, it says the permit was rejected. The case itself has
the same fingerprint in both copies. Verifying the case fingerprint is
useful, but cannot discriminate between these two supplied source bodies.

Ask what the receipt actually commits to: the record, its direct
references, the versioned bodies reached through those references, or a
complete declared dependency graph? A missing or ambiguous reference is
an unresolved obligation, not permission to choose whichever source is
convenient. A separately authenticated immutable content-addressed source
store may already provide the binding and need not be hashed twice.
Direct reference binding is still not transitive closure, authentication,
proof that a quote is accurate, or a judgment about the source's truth.

The [two ledgers exercise](../../cases/two-ledgers.md) and
[reference and reconciliation models](../../formal/REFERENCE_BINDING.md)
make two distinct boundaries explicit: stable names do not guarantee
stable referents, and a discrepancy does not select its own correction.

> A discrepancy is a question, not a verdict; a receipt is as broad as what it binds.

## Two phases, one name

A later statement of the rules cannot establish what the rules were before
a decision. Even a digest check may lose the difference: if a pre-decision
and post-decision manifest share an identity, a last-wins merge can quietly
discard the earlier commitment. Verify each separately, and distinguish
conflicting values from missing observations. Do not silently interpret
a skipped check as an agreement.

A legitimate amendment is possible. Give the changed object a new version
and preserve the old rule, the reason for the change and its authority.
If both manifests are expected to describe the same immutable identity,
their disagreement instead calls for reconciliation. Repeated identical
digests need not require two physical reads, provided each receipt remains
independently bound to that same observation.

See [the later ledger](../../cases/two-phase-receipt.md) and the
[phase-receipt boundary](../../formal/PHASE_RECEIPTS.md). Neither a seal
nor this finite check establishes that a commitment was independently dated,
that a withheld original matches, or that the grader understood it.


## The first five rows

Imagine a licensing register with two kinds of decision: an office can
be listed or explicitly removed. The register also includes background
entries for other offices. A clerk writes a little program to copy the
first five names into a list of approved offices. On the first day the
five listed entries happen to come first. The next day's editor sorts
the same rows by name, changing neither decision nor status. Now the
program can admit a removed office and overlook an approved one.

Bind each assertion to the exact subject, status, register version and
applicable rule. Ask whether reordering the same entries changes the
answer. A missing entry is not necessarily a removal; a record of
removal is not a finding about every related office. A status in an
authentic list can still leave its legal or practical significance
unsettled.

The strongest objection is that some lists genuinely encode rank,
priority or sequence, and a warranted cutoff can make position itself
material. Preserve the order and its independently defended meaning
in that case. Our [finite control](../../formal/REFERENCE_BINDING.md#status-does-not-follow-row-order)
addresses lists whose statuses are explicit properties of their rows.
It does not establish the correctness of a real license or register.

> An editor's change of arrangement should not become an officer's new authority.

## Which order ended?

Imagine a supervisory board issues two orders to the same office: one
about access and another about accounts. The office publishes an annual
report saying that the first order ended. The original terminating
instrument has not been obtained. The earlier inquiry, which marked
the first disposition unverified, and the later report are not
necessarily inconsistent. The report changes what can responsibly be
said; it does not supply the missing instrument. If the board's
terminating record later arrives, it still does not resolve the second
order merely by naming the same office.

Preserve the authority, affected entity, exact proceeding or order
identifier, conduct scope, effective date and date of observation.
Record the reported outcome beside the evidence still needed for a
stronger claim. Do not replace that distinction with one organization-
wide label. Completion of an order may leave injuries, further
proceedings or duties of repair unresolved. Conversely, it would be
unfair to keep describing a resolved requirement as active merely
because another requirement remains.

The strongest objection is that the authoritative act may be an
official notice rather than a separately retrievable order, and a
reliable report can justify provisional action. Ask what the applicable
rule makes operative and how much evidence the particular action needs.
Our [limited model](../../formal/REFERENCE_BINDING.md#a-reported-disposition-and-its-instrument)
separates two kinds of observation; it does not adjudicate any real case,
recognize every valid form of notice or establish current legal effect.

> The end of one proceeding is not the end of another; the statement of an ending is not always its instrument.

## The right warning on the wrong file (AUDIT-BINDING-001)

Imagine a council that keeps a register of applications and a separate
audit of its supporting documents. Both tables contain two rows. The
first application's supporting record is missing, while the second
has a record but an unresolved conflict. A clerk sorts the audit by
the date it was performed, then attaches its warnings to applications
by position. The number of applications, findings and warnings is
unchanged. Yet the applicant asked to supply a missing document may
already have supplied it; the actual gap may go unaddressed.

This is not merely a wrong verdict. The receipt has lost the object
to which the verdict belonged. The same defect can follow an audit
of transfers, a graph of institutions, a court index or a log of
reviewable decisions.

Keep a distinct occurrence identifier inside the frozen input
snapshot, the content to which the audit applied, and the audit
rule. For a claimed one-to-one review, reconcile each input against
exactly one audit row. Reject duplicate, missing and out-of-scope
rows. A new body under the same identifier or new rule under the same
description needs a new check. Equal totals, equal lists of warnings
and a successful render do not show that the attachment survived.
Counting only the displayed records cannot detect a dropped input
that never reached the display.

A retained pair of 1,452-row registers illustrated the distinction:
all seven shared identifying fields aligned in their supplied order.
An offline reversal of the audit preserved every row and flag total
but changed 922 positions' flag pairs. Matching the shared coordinates
and occurrence restored all supplied attachments. This is a
structural comparison, not a finding that the original published
audit was misaligned or its flags were substantively correct.

The objection is important. In an immutable export with a verified
ordering contract, a positional join can be sound. For a many-to-one
audit, a duplicate-detection study or a deliberately restricted view,
the right contract may not be a one-to-one join. Preserve explicit
dispositions, transformations and checked crosswalks rather than
manufacturing unique identifiers or withholding useful partial
findings. The rule is to test the actual contract. A body fingerprint
does not authenticate the record, and the seven shared fields of a
comparison do not bind fields absent from that comparison.

[The limited formal model and checker](../../formal/REFERENCE_BINDING.md#binding-audit-rows-to-the-frozen-input)
distinguish structural attachment from substantive audit and completeness.

> A true warning attached to the wrong person can become an injustice.
