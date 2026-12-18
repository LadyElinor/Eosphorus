# TURBO-001 · the unchanged ranking and the moving baseline

**Checkpoint:** 18 December 2026  
**Starting Eosphorus main:** `e15bc7aa55dbf04364a01808c45c8201ff4121f1`  
**Source:** [TurboveClaw](https://github.com/LadyElinor/TurboveClaw/tree/efe29a184986cbf562a9847c2ac52a2990bfaca2), `efe29a184986cbf562a9847c2ac52a2990bfaca2`, tree `5f3d2306c0a28fcb39aecbf1ae9bee388702ff5e`.

## Exact scope

Positions **1–100** in the preserved inventory, from `README.md` through
`benchmarks/suite/recall_d1536_4bit.py`, fully inspected (551,302 bytes).
This covers the project/configuration/license/changelog/CI/release files,
the 126-package Cargo lock (all entries inspected), chart and dataset
generators, all proof-of-concept scripts and retained JSON, both PNGs
(visually inspected), all retained main benchmark JSON, and the three first
suite scripts. The JSON records were read as complete lossless compact
representations. The plots use different vertical scales across panels.
No source repository was changed. The inventory and pin are unchanged.

Separate, out-of-inventory review covers **12 complete historical file
versions**: the six `benchmarks/results/recall_*.json` files at
`7cd50707ec68e939eda0b91fdb8234c72bb3c077` (the parent before the
length-renormalization change), and the six at
`8e03739f0052806fd848211db7d6c94846c56f17` (the correction). They are
listed individually in `linked_reviews.tsv`. In the corrected revision all
six values match the retained Rust prototype recall records. The source's
144-commit ancestry was counted; relevant changed-file metadata for
`8e03739`, `fbcbf26` (TQ+ calibration) and `f410941` (x86 accumulator
flush) was inspected, not their whole trees. The sole exposed branch is
`main` at the pin, no Git tags were returned, and the connector returned
zero push workflow runs at the pin. This does not verify a published wheel,
crate, upstream repository, or release. The README links upstream
`RyanCodrai/turbovec`, PyPI, crates.io, two papers, FAISS and external
datasets; these are separately referenced dependencies, not additional
reviewed site or conversation units. Distribution artifacts, upstream
issues/PRs and source datasets remain external version questions. No owned
public site or accessible conversation was identified through this pinned
snapshot; neither is counted. Unknown archives remain unquantified.

## Retained arithmetic

All 16 current speed cells identify dimension, bit width, architecture and
single/multithread class. The README and scripts describe 100,000 vectors,
1,000 queries, k=64 and median of five runs. The JSON itself omits actual
thread count, host/software versions, dataset digest, raw timings and run
revision. ARM latency reductions against its paired FAISS values range from
10.27% to 19.43% (throughput improvements 11.44% to 24.12%). On x86 2-bit,
all four retained TQ latencies are higher than FAISS (2.90%–8.45%); 4-bit
has three wins and one tie (0%–4.73% latency reductions). Thus the current
README's approximate universal ARM 12–20% and near-1% x86 2-bit ST language
does not exactly describe the retained cells under either a consistent
latency or throughput interpretation. Baseline and prototype speed records
also use different observed FAISS timings in several cells. Neither an
uncorrected cross-cell ratio nor a different denominator is a controlled
same-session contrast.

Recall is exact top-one containment in a returned top-k set, not recovery of
all k members or the whole ordering. GloVe uses 10,000 queries in retained POC
records, OpenAI 1,000, and the latter have seed 42 and a seeded disjoint
database/query slice. The current six R@1 differences (TQ minus FAISS, points)
are +1.9, +0.8, +1.7, +0.2 (1536/3072 x 2/4 bits), −0.06 and +0.88
(GloVe 2/4-bit). The current README's 0.4–3.4 points and GloVe differences
describe an earlier set, not the retained current tables. The compression
records are file sizes against raw FP32 bytes (MiB despite the MB label),
not measured process RAM. For example 100,000 x 1536 x 4 / 2^20 = 585.9375
MiB; ratios use unrounded sizes, so dividing printed one-decimal fields is
not an exact reproduction. The chart generator hard-codes the compression
figures rather than consuming `compression.json`.

## Version substitution reverses a result

In `comparison.py`, the label for the old baseline names package 0.4.3, but
`load_cell` reads mutable `../results/recall_*.json`. The old plot and file
versions survive in the Git history. The full six-cell R@1 reconstruction:

| Cell | Old at `7cd5070` | Prototype at `8e03739` | Current | True old-to-proto delta | Regenerated delta |
| --- | ---: | ---: | ---: | ---: | ---: |
| GloVe 2-bit | .5053 | .5524 | .5637 | +.0471 | -.0113 |
| GloVe 4-bit | .8115 | .8440 | .8498 | +.0325 | -.0058 |
| d1536 2-bit | .870 | .906 | .891 | +.036 | +.015 |
| d1536 4-bit | .955 | .970 | .974 | +.015 | -.004 |
| d3072 2-bit | .912 | .924 | .929 | +.012 | -.005 |
| d3072 4-bit | .967 | .980 | .974 | +.013 | +.006 |

Running `MPLBACKEND=Agg python3 benchmarks/rabitq_poc/comparison.py` on a
disposable exact-pin copy reproduces all the last-column values (four signs
reverse), not the result shown in the retained PNG. Original and regenerated
PNG SHA-256 respectively
`378bc2dea03dcad2140ba0ba41857ff94b071285478f86345403351db8268386`
and `95c74e06617e5e2adf8b10290f30e97f275f7a3dbeb3d25941ace06a08e3f4cb`.
The arithmetic, not a digest difference alone, establishes the changed
comparison. The older artifact is not thereby invalidated: preserve a
version-bound baseline to regenerate it. At the correction commit the main
recall files already contain the prototype results.

## A top-ten match with 200 incorrect scores

Replayed `python3 benchmarks/rabitq_poc/kernel_math_comparison.py 3072` on
Linux x86-64, Python 3.12 and NumPy 2.3.5. The isolation script compares
200 synthetic code/LUT vectors against its unbounded integer sum at seed
42. At d=3072, cap=21, all paths match. At cap=127, the old unflushed x86
simulation disagrees on 200/200 decoded scores, maximum absolute difference
1310.72, while its top-ten set overlap is **10/10**. Both periodic-flush
variants match all 200 values to the stated 1e-9 tolerance. At d=200, cap=127,
all paths match. This supports the arithmetic fix by a narrow exact-reference
test, not a production SIMD build, cross-architecture reproducibility or
ranking guarantees for all inputs. Worst-case paired lookup sum
`256 * 2 * 127 = 65024` fits unsigned 16 bits; `1536 * 127 = 195072` does not.

No Rust toolchain was available on this host; FAISS and h5py were absent,
and no raw dataset or dumped Rust state was tracked. The raw recall, actual
SIMD speed, build/installation and packaging checks could not be replayed.
The source's CI design covers three OSes, fresh wheel installs and optional
integration dependencies; its release workflow tests Linux and Windows
core wheels, but macOS does not execute that wheel smoke test in the shown
release job. A workflow design is not evidence of an executed run or
artifact identity. Source build tests are a next-batch question.

## Warranted transfer

[Chapter XXIV](../../book/III/24-score-boundary.md), the [case](../../cases/same-order.md),
[Python](../../score_boundary.py) and [Lean](../../formal/SCORE_BOUNDARY.md)
keep order, score identity and threshold decisions separate. The formal
model uses integer scores on the same candidate type and shows that uniform
translation preserves the entire weak order and that agreement at every
integer threshold fixes scores. It exhibits opposite eligibility at a fixed
cut despite equal ordering. These do not warrant an actual threshold,
identify a score's provenance or generalize the tested kernel error. A
rank-only retrieval claim can remain entirely legitimate; it is the transfer
to a score- or threshold-dependent use that requires new evidence. The
selection, reference population and baseline are supplied and must be bound
by the actual evaluation.

## Remaining questions

1. Can the raw benchmark datasets, exact seeds, installed package identities,
   hardware/thread settings and timed repeats be recovered and reproduced?
2. Can a historical chart generator consume immutable baseline and prototype
   inputs rather than a live directory? Verify all remaining plots.
3. Does the pinned Rust implementation, including fallback, persistence and
   wrapper filtering, preserve all claimed identities and semantics? How do
   the release and source interfaces differ?
4. Can an unfamiliar holdout and independent users assess retrieval semantics,
   score calibration and decision consequences, including missed people?

## Next checkpoint

TURBO-002 covers positions **101–180** of the same pin, from
`benchmarks/suite/recall_d3072_2bit.py` through
`turbovec/tests/tqplus_calibration.rs`: remaining benchmarks, generated charts,
integration/API documents, downstream build lock, core, bindings and tests.
Then `agent-usdc-escrow` positions 1–32 at
`2c68fef17eca2c871941ecc0a8249bcda113e76f` remain. After the present row the
fixed inventory is **2,930 read, 112 open, zero excluded or blocked**.

Local Eosphorus validation: all 250 Python unit tests passed, the inquiry,
corroboration, telemetry, observation and score examples passed, and the full
Lean check completed successfully (including the changed-outcome controls).
The new Lean statements report only the standard axioms listed in
`formal/SCORE_BOUNDARY.md`, not `sorryAx`. These are local checks, not proof
of the source benchmarks or independent human validation.
