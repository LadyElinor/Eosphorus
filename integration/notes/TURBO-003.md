# TURBO-003 · Can the comparison discriminate?

Pinned source: [TurboveClaw](https://github.com/LadyElinor/TurboveClaw/tree/efe29a184986cbf562a9847c2ac52a2990bfaca2), tree 5f3d2306c0a28fcb39aecbf1ae9bee388702ff5e.
Read the complete 18 outstanding paths at positions 147–153, 163, 166,
168–169, 171–176, 178 (all remaining Python and Rust tests, core lib
and search implementation). No additional historical version counted.
This completes all 180 paths at this inventory pin.

## Findings and dispositions

* **Correct test premises.** In `turbovec/tests/distortion.rs`,
  `unit_sphere_vectors` initializes xorshift with the seed times an
  odd constant; the two tests `cross_query_variance_tightens_with_more_bits`
  and `self_query_recall_at_1` use seed zero for the database. The state
  stays zero, Box–Muller receives the same two uniforms each time, and
  all rows at a fixed dimension are identical. The self-query test
  therefore cannot identify 200 different input directions; the cross
  query experiment compares a repeated direction, not the promised
  population of independent directions. A separate nonzero-seed
  self-score experiment remains distinct; the Beta quadrature is a
  different, analytical test. The cross-query top-1 dispersion is in
  any event not the estimation error relative to matched exact scores.
  The synthetic Python control reproduces the state recurrence only:
  1 distinct state among 102,400 draws at zero, versus 200 of 200
  nonzero-seed draws for the control. No claim that the native suite
  was run, or that its ordinary nondegenerate datasets fail.
* **Retain and qualify parity.** Core filtering tests compare masked
  results with a dense scan, including tail queries, sparse masks,
  unknown IDs, zero effective k and swap-remove. Agno explicitly tests
  that unsupported lists are ignored, confirming TURBO-002. Haystack
  and LangChain test rejection of malformed filters; LlamaIndex tests
  IDs intersect filters and missing-key semantics but not an explicitly
  empty ID list. Distinguish caller authorization from upstream API parity.
* **Retain field and generation boundaries.** Historical comments in
  Python integration tests identify intentional loss of full embeddings,
  Agno origin and size, older LlamaIndex relationships, and Haystack
  blob/sparse fields on v1. Later tests check richer fields and source
  identity, but schema recognition alone does not imply original fidelity.
  Some replacement tests check only count or the sole surviving ID. In
  concurrent_search.rs, the cache invalidation check tests in-range IDs
  after extension, not that the new records can actually be reached.
  The global skip counter can be incremented by concurrent tests, so its
  delta does not identify this particular query's path. The stronger
  IdMap race test compares full scores and IDs, while most native
  concurrency tests compare indices or result lengths.
* **Defer uncommon runtime and invalid-input boundaries.** The x86 block
  producer interleaves nibbles, whereas the scalar reader treats each
  lane byte as one vector; the non-x86 producer uses that sequential
  layout. The x86 runtime fallback calls the scalar reader. A source-level
  two-lane comparison gives different interpretations of identical length
  arrays; that is a reason to test the fallback against a reference, not
  a demonstrated failure on a normal target. The standard x86-64-v3
  target includes AVX2, so this fallback may be unreachable there.
  Direct core lazy add commits dimension after coordinate validation
  but before flat-add shape validation; IdMap has additional shape guards.
  Reject invalid dimensions before changing state in a future upstream
  review. Native compilation and framework dependencies are unavailable;
  no exploit or production impact inferred.
* **Transfer:** [Book III XXIV](../../book/III/24-score-boundary.md)
  adds realized-input discrimination and independent reference controls.
  The existing score, scope and artifact-binding proofs express the
  relevant logical boundaries; no duplicate theorem is warranted.

## Next and validation

After this checkpoint: 3,010 read, 32 open, no exclusions or blocked
paths. Next: **ESCROW-001**, all 32 fixed paths in agent-usdc-escrow at
2c68fef17eca2c871941ecc0a8249bcda113e76f. Source read only: no deploy,
transactions, signing or contacts. Keep separate linked sources,
published sites and accessible conversations outside the fixed denominator.

Local Python: 256 tests passed, inquiry and git diff check passed. Full pinned Lean check passed; no formal modules changed.
