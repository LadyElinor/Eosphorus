# TURBO-002 · The restriction and the record generation

18 December 2026. Source: [TurboveClaw at the original pin](https://github.com/LadyElinor/TurboveClaw/tree/efe29a184986cbf562a9847c2ac52a2990bfaca2),
tree `5f3d2306c0a28fcb39aecbf1ae9bee388702ff5e`.
Starting Eosphorus main `3a600b24a3428c525d2a5eb7fa5f44659a3f9909`;
TURBO-001 passed hosted run 313 (examples and formal) before a leased
fast-forward. No source edits.

## Coverage

62 pinned paths wholly inspected: positions 101–142 (remaining benchmark
scripts, all chart sources, visual header, API and integration guides,
downstream lock and example, Python packaging and Agno adapter), 143–145 (remaining three adapters), 146
(Python Rust binding), 154–162 (core manifest, build, examples, codebook,
encode, errors, ID map and IO), 164–165 (packing and rotation), 167 and 170 (codebook and encoding tests),
177 and 179–180 (rotation, deletion and calibration tests).
Repeated scripts, README, lock and SVGs were inspected by complete comparison
with an already fully read base: all changes plus previously read unchanged
content. All other text in these ranges was inspected in full. The header PNG
was viewed; it is a promotional illustration, not benchmark evidence.
No read credit for the large core/search files or remaining native
test files. No new linked version inspected; earlier 12 individual historical
recall files remain in linked_reviews.tsv. No new owned public site or private
conversation identified from these paths; external framework pages remain
linked external sources, not a completed review.

## Findings and dispositions

* **Retain, qualify — benchmark binding.** Remaining speed scripts use seeded
  sampling, 100K normalized vectors, 1K queries, one warm-up, five timed
  repeats and median latency, FAISS IndexPQFastScan. Recall uses a different
  IndexPQ comparison, true top-1 in returned top-k. The x86/ARM versions
  vary labels and output paths, not CPU detection; single-thread settings
  constrain Rayon and FAISS, multi-thread variants do not establish a count.
  Regenerated all eight SVGs using `python3 benchmarks/create_diagrams.py`
  on a disposable copy of the pinned scripts and results: every output
  byte-identical to its pinned SVG. This corroborates generation, not hardware
  or dataset provenance. Axis rounding and the finite metric remain visible;
  compression chart uses hard-coded serialized size approximations. No
  hardware timings or paper result inferred from reproduction.
* **Correct — format and interface revision.** docs/api.md describes a
  nine-byte positional format and TVIM v1. Current io.rs writes TVPI/TVIM
  magic, v3, a shared nine-byte header, packed codes, scales, calibration
  length and data; TVIM adds external IDs. v2 is understood as identity
  calibration; v1 is rejected because the scalar meaning changed.
  The core manifest is 0.8.0 and admits bit widths 2/3/4 in its constructor
  error contract, wrapper packaging is 0.7.0, downstream lock has core
  0.7.0, and README/API guides advertise 2/4. The downstream lock also differs
  in dependency versions and omits the Python binding graph.
  Do not treat a guide, lock, version label and installed artifact as the
  same thing. Rebuild from source vectors if required by the actual format.
  The downstream example checks shape, index bounds and loaded metadata,
  not equality of scores after reload.
* **Add — distinction between applied and intended restriction.** In
  `turbovec-python/python/turbovec/agno.py`, `_resolve_filter_to_handles`
  returns None for list filters (unfiltered), and also for non-dict/empty
  filters. Both sync and async search use an unrestricted path for None,
  while an empty matching set returns no documents. The integration guide
  explicitly describes ignoring structured list filters for compatibility.
  The core IdMapIndex allowlist instead rejects empty/unknown inputs and
  deduplicates IDs; Python binding validates before sending it onward.
  Core result containment is therefore not caller-policy containment.
  Strong objection: deliberately requesting unrestricted retrieval is a
  legitimate use, and compatibility with the upstream reference interface
  can be intentional. It is not evidence that unsupported access restrictions
  can be discarded. Isolated execution of the exact method body (AST extracted, toy data,
  no third-party import or native index) gave None for absent and list filters,
  [1] for a matching dictionary and [] for an unmatched one. LlamaIndex
  resolves empty node/doc ID lists with truthiness, so both absent and
  explicit empty lists returned [1, 2] on a two-record fixture; a nonempty
  explicit list returned [1]. Its query dispatch likewise uses truthiness.
  This supports a strict distinction between empty and unrestricted
  selections at an authorization boundary; neither adapter claims to be
  a complete authorization engine. No actual tenant disclosure established. The new
  synthetic scope proof and three tests check Eosphorus's proposed boundary,
  not an executed Agno package.
* **Retain, qualify — IDs and persistence.** IdMapIndex validates duplicate
  incoming IDs before adding, changes mapping only after successful inner
  add, and mirrors swap-remove; loading rejects duplicate external IDs.
  Agno issues unique internal handles, derives string IDs from base ID and
  supplied content hash, saves index and JSON sidecar sequentially, and
  rebuilds reverse maps after loading. Schema version and dimension checks
  on JSON do not bind the two files to one generation. A repeated derived
  ID may replace the reverse mapping while leaving the earlier handle in
  the store; an upsert deletes existing content-hash entries before
  insertion. These are source-level review observations and hypotheses
  for an interrupted-save/duplicate/failure test, not a demonstrated
  incident. A valid ID alone is not identity of the returned document.
  All three other wrappers write a sequence of index then JSON, rather than
  verifying a joint captured generation. LangChain and Haystack may delete
  an existing record before validating the replacement vector; LlamaIndex
  rejects intra-batch duplicate node IDs explicitly, but also removes existing
  entries before replacement embedding validation. The LlamaIndex guide
  claims NOT / ANY / ALL and insensitive text search unsupported; current
  code supports these and distinguishes case-sensitive from insensitive text
  match. Older LlamaIndex sidecar v1 is intentionally reconstructed with
  reduced node fidelity; current v2 stores full node metadata. Haystack
  v2 includes blobs/sparse embeddings, v1 loads with those fields absent.
  LangChain and LlamaIndex explicitly reject MMR rather than silently
  substitute similarity. These are good design distinctions, not executed
  end-to-end results. Reuse the existing artifact-binding and continuity
  principles, not a duplicate proof of persistence.
* **Retain — numerical boundaries.** Encoding stores the norm divided by
  reconstructed self-inner-product (clamped away from zero), rather than
  a bare norm. Calibration uses first-batch marginal quantiles, identity
  below 1000 samples or near-degenerate span, and accepts existing
  calibration for subsequent batches. Deterministic seeded QR determines
  the rotation, but matching source algorithm does not prove hardware
  equality. kernel_xtest.rs sorts returned IDs and deliberately omits
  scores; its comments acknowledge rank-position swaps. The smoke test is
  an equality-of-selected-set check, precisely not absolute-score parity.
  The calibration tests explicitly model two prior defects: empty initial add
  locking identity and a v2 reopen encoding new vectors with a parameter
  set not retained by search. They require a nonidentity saved trailer
  after empty-then-large add and identity after v2-then-large add. Those
  are valuable regression designs; they do not themselves prove score
  parity or actual execution. The rotation/encoding tests cover finite
  tolerances, shape, scale identity and deterministic repetition, and
  swap-remove tests track live original IDs at changed slots. One deletion
  assertion explicitly only rejects the vacated slot as top-1, rather than
  identifying the removed vector as an entity. The remaining native
  implementation, fallback and tests must still be checked. No Rust toolchain, FAISS or raw dataset
  available on the host. No Rust or installed wrapper replay claimed.

## Transfer and next checkpoint

[Book III XXIV](../../book/III/24-score-boundary.md) now separates
effective and intended selection; [Lean](../../formal/SCORE_BOUNDARY.md)
proves containment transfer under the missing hypothesis and a countermodel.
The Python controls distinguish accidental output safety from binding the
restriction. A genuine access decision still requires independently
warranted authority and actual artifact/record binding.

Next **TURBO-003**: positions 147–153 (Python tests), 163 (core lib), 166, 168–169, 171–176, 178 (search and
remaining Rust tests) at the same pin. 18 outstanding paths; inspect all source,
pay particular attention to first-batch calibration on reopen, filtering,
invalid inputs, duplicates, version migration, native kernels, and
two-file persistence. Then agent-usdc-escrow 1–32 at the original
`2c68fef17eca2c871941ecc0a8249bcda113e76f`.
After this checkpoint: **2,992 read, 50 open, zero excluded/blocked**.
Further linked versions, site and conversation accounting remain separate.

## Validation

Local Python: all 253 tests passed, inquiry and score examples passed.
Full Lean check using pinned 4.19.0 completed, including altered-outcome
controls; both new scope theorems report no axioms, no sorryAx. Initial
plain invocation could not find Lean on PATH; retry with the already
installed pinned toolchain succeeded. Git diff check and the unchanged
inventory validator passed. The AST-isolated source method results above
are not installed-wrapper tests.
