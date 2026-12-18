# ESCROW-001 · Settlement and its record

Source: [agent-usdc-escrow at the fixed pin](https://github.com/LadyElinor/agent-usdc-escrow/tree/2c68fef17eca2c871941ecc0a8249bcda113e76f),
tree 61697a3a331e1d12c8378acaeed6eb3886679ab3. Inspected all 32
paths (1–32), including both proof images and the full dependency
manifest. No wallet, deployed contract, bot, faucet, transaction,
external service or source repository was modified or operated.

## Findings

* **Retain, qualify — terminal guard versus delivered service.** The
  [contract](https://github.com/LadyElinor/agent-usdc-escrow/blob/2c68fef17eca2c871941ecc0a8249bcda113e76f/contracts/AgentEscrow.sol)
  sets its released flag before transfers; only the named provider
  accepts and declares completion; either party or a third party can
  perform the last eligible settlement action. The tests describe
  local mock-token settlement, not real-world service delivery.
  Provider completion contains no independently tested service-result
  condition; the provider bot's output is expressly mock. The expiry
  condition opens a refund route but does not close the completion
  route. An accepted, unsettled, incomplete job after expiry can
  satisfy both guards, and the first successfully recorded transition
  determines which subsequent action is permissible. The tests check
  both settled terminal cases but do not assert that expiry alone
  forbids completion. The protocol is explicitly a narrow demo; a
  more elaborate dispute mechanism would have costs and should not be
  presumed necessary in every voluntary exchange.
* **Correct — settlement is not reporting idempotency.**
  `app/indexer/indexer.js` increments agent counters and volume on
  every replay of observed events even when the job row is unchanged.
  An exact isolated SQLite replay of the source schema, UPDATE and
  increment statements with invented data showed one released completed
  job, one reported provider completion and 5,000,000 base units after
  one observation; replay gave one unchanged job, two reported provider
  completions and 10,000,000 base units. This is not a chain replay.
  The screenshot shows four completed jobs in the overview but six in
  one provider's row, and 28 settled units; the four visible released
  rows sum to 18. Differences in scope or duplicated reporting could
  explain the mismatch; no actual duplicate event or disputed payment
  established. Refunds are attributed to clients in provider aggregates,
  while overview refunds use job states. The two reported success
  rates therefore need not measure the same population. A completed
  assertion can precede settlement, and a pending job is omitted from
  the success denominator. Embedded fallback data is marked sample
  and itself has 47 completed against 20 total, so cannot establish
  genuine metrics. No report implies service quality.
* **Retain — scope and recovery.** The indexer has no durable checkpoint
  or event-identity table, does not bind each row to a chain/contract
  version, and may reprocess a partially completed batch. Restarts
  without historical replay can miss events. The client waits for an
  event after job submission; the provider begins polling at the
  current tip. Hence a robust reader requires historical reconciliation,
  deduplication, durable atomic projections and actual receipt checks.
  A permissionless finalization path reduces coordination dependence
  but does not guarantee a caller or timely settlement. Do not infer
  token-behavior safety, economic fairness, licensing, regulatory
  compliance or production security from this source-only review.
* **Version control.** At separately inspected revision
  8d26f26280e0a58c1bf7a611a5f35accb274c4a0 the complete README
  identifies the deployment shown in the images, and the complete
  contract lacks the positive-duration guard. The complete address
  file at 903a83a31eb0163ae524d4d774fbdcf084402b65 names the
  different deployment retained at the inventory pin. These three
  historical path-versions are recorded in the linked ledger. The
  original proof links were retained across the change; no independent
  chain query or historical deployment-bytecode match was performed.
  Do not assign the screenshots to the later address or assume that
  source version equals deployed bytecode.
* **Dependency scope.** The lockfile was inspected structurally as
  the whole parsed JSON: root and all 624 non-root package names and
  versions, 1,028 declared dependency references checked against
  ancestor resolution and semver, 9 absent optional peer references,
  3 matching npm aliases, no other range disagreements, all 624
  registry URLs and SHA-512 digest formats, all schema fields including
  flags, native install scripts, deprecations, license entries, bins,
  funding, engine bounds and platform exceptions. Eight packages bear
  deprecation notices, seven lack license metadata, four advertise
  install scripts. The lock manifest matches package.json; the README
  calls the project MIT while package metadata says ISC. This checks
  the full manifest, not the package tarballs, actual registry hashes,
  licenses or security. No install or dependency retrieval; Hardhat
  unavailable, so no Solidity suite rerun.

## Transfer and validation

[Book III XXV](../../book/III/25-settlement.md) distinguishes a terminal
state, projection, delivery and outstanding obligation. The
[Lean model](../../formal/SETTLEMENT_REPORTING.md) proves six named
results with five examples: four axiom-free, two use propext,
no sorryAx. Local complete Lean 4.19.0 check passes. Local Eosphorus
Python tests: 259 passed, including three synthetic reporting controls.
The independent source-SQL replay is described above. No binary
or on-chain validation is claimed.

After ESCROW-001: **3,042 read, zero open, excluded or blocked** in the
original public Git inventory (31 fixed repository snapshots).
The separate scope reconciliation is [EDITION-001](EDITION-001.md).
