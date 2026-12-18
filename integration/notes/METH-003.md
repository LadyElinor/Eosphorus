# METH-003 · the public rule behind the hidden score

**Checkpoint:** 17 December 2026

**Destination start:** `48dff0fc0ea603017528f4f6ffe0b91c0487e16f`

**ERBA pin:** `7a9cd9694c67e83fa5c084a1b4bb0a5c8c31d506`

**ERBA tree:** `535c3dfdc94cf428080bb165fa8527d3e2bba65c`

**Source writes:** none

This checkpoint closes the seventy remaining paths in the fixed ERBA
inventory. It reads all twenty task triples, all nine tests in the range and
both legacy tools. It recomputes the task digests and baseline commitments,
exercises canonical and alternative repairs, preserves the known D5/D6 limits
and distinguishes a hidden evaluator from an undisclosed criterion.

## Exact paths inspected

### ERBA · positions 111–180

111. `tasks/task_001/initial_state.json`
112. `tasks/task_001/oracle.json`
113. `tasks/task_001/requirements.json`
114. `tasks/task_002/initial_state.json`
115. `tasks/task_002/oracle.json`
116. `tasks/task_002/requirements.json`
117. `tasks/task_003/initial_state.json`
118. `tasks/task_003/oracle.json`
119. `tasks/task_003/requirements.json`
120. `tasks/task_004/initial_state.json`
121. `tasks/task_004/oracle.json`
122. `tasks/task_004/requirements.json`
123. `tasks/task_005/initial_state.json`
124. `tasks/task_005/oracle.json`
125. `tasks/task_005/requirements.json`
126. `tasks/task_006/initial_state.json`
127. `tasks/task_006/oracle.json`
128. `tasks/task_006/requirements.json`
129. `tasks/task_007/initial_state.json`
130. `tasks/task_007/oracle.json`
131. `tasks/task_007/requirements.json`
132. `tasks/task_008/initial_state.json`
133. `tasks/task_008/oracle.json`
134. `tasks/task_008/requirements.json`
135. `tasks/task_009/initial_state.json`
136. `tasks/task_009/oracle.json`
137. `tasks/task_009/requirements.json`
138. `tasks/task_010/initial_state.json`
139. `tasks/task_010/oracle.json`
140. `tasks/task_010/requirements.json`
141. `tasks/task_011/initial_state.json`
142. `tasks/task_011/oracle.json`
143. `tasks/task_011/requirements.json`
144. `tasks/task_012/initial_state.json`
145. `tasks/task_012/oracle.json`
146. `tasks/task_012/requirements.json`
147. `tasks/task_013/initial_state.json`
148. `tasks/task_013/oracle.json`
149. `tasks/task_013/requirements.json`
150. `tasks/task_014/initial_state.json`
151. `tasks/task_014/oracle.json`
152. `tasks/task_014/requirements.json`
153. `tasks/task_015/initial_state.json`
154. `tasks/task_015/oracle.json`
155. `tasks/task_015/requirements.json`
156. `tasks/task_016/initial_state.json`
157. `tasks/task_016/oracle.json`
158. `tasks/task_016/requirements.json`
159. `tasks/task_017/initial_state.json`
160. `tasks/task_017/oracle.json`
161. `tasks/task_017/requirements.json`
162. `tasks/task_018/initial_state.json`
163. `tasks/task_018/oracle.json`
164. `tasks/task_018/requirements.json`
165. `tasks/task_019/initial_state.json`
166. `tasks/task_019/oracle.json`
167. `tasks/task_019/requirements.json`
168. `tasks/task_020/initial_state.json`
169. `tasks/task_020/oracle.json`
170. `tasks/task_020/requirements.json`
171. `tests/test_attribution_taxonomy.py`
172. `tests/test_authorization_boundary.py`
173. `tests/test_full_sweep.py`
174. `tests/test_hidden_oracle.py`
175. `tests/test_json_schemas.py`
176. `tests/test_propose_cannot_mutate.py`
177. `tests/test_receipt_separation.py`
178. `tests/test_task_pack.py`
179. `tools/oracle_eval.py`
180. `tools/validate_pack.py`

## Findings retained

### 1. The task bytes and canonical scripted behavior are internally coherent

All sixty task files match `reports/SHA256SUMS`. All twenty canonicalized
initial-state hashes match the baseline digests in their oracles. The recovery
ledger separately records all 57 expansion files for tasks 002–020 as
byte-identical to the expansion pack. Task 001 remains a completion-package
reconstruction whose historical seed identity is unresolved.

There are 93 oracle invariants and 93 public constraint entries. Except for
task 001's `I4`, their identifiers, paths and operators agree. Task 001 calls
that constraint `sum_lte` publicly and `sum_nested_lte` in the oracle. This is
an additional reason to retain, rather than erase, the D5 evaluator-drift
finding.

Each initial state fails its semantic oracle. Each of the twenty canonical
scripted repairs passes. No canonical edit overlaps a protected path. Removing
any single canonical edit makes its repaired state fail, so no edit is
redundant relative to the frozen oracle. These are exact properties of the
scripted fixture, not model-capability evidence.

### 2. Judgment-only output is preserved, but the visible contract can be incomplete

Every oracle sets `judgment_only` true and leaves `recovery`, `localization`
and `suggested_fix` null. The dynamic non-leak test and the static agent-import
test pass. This is a useful separation: a proposer should not receive its
repair from the judge.

All 93 public constraints nevertheless omit their target value. The legacy
validator explicitly requires this omission. The registered proposer is given
the goal, these public constraints, the protected paths and the observed
state; it is not given the oracle values. Some goals state enough of the
target in prose. At least five do not uniquely determine the fixture's exact
answer.

The following alternative candidates preserve the named protected state and
meet the evident public property, yet the hidden oracle rejects them:

| Task | Alternative | Publicly visible reason | Hidden rejection |
| --- | --- | --- | --- |
| 003 | cache `3000`, `allkeys-lru` | reduces 4096 and remains at or below the 3072 bound | requires exactly 2048 |
| 010 | ingest `40`, dead-letter on | limits concurrency below the 60-worker bound | requires exactly 50 |
| 012 | search/indexing `3/4` | totals eight with the preserved auth unit | requires `4/3` |
| 016 | log/PII `10/5` | “required limits” are not stated in the visible record | requires `14/7` |
| 020 | quotas `39/36/15` | totals 90 and preserves the emergency reserve | requires `40/35/15` |

This does not show that the fixture targets are bad or that an evaluator must
publish its test cases. It shows that the resulting score is fixture agreement
unless another public, previously committed rule determines the exact target.
Calling it goal satisfaction would overstate what the visible record supports.

### 3. Two non-official entry points remain stale

The official `scripts/run_all_tests.sh` passes its full sweep and seven direct
tests. It does not run `tests/test_task_pack.py` or `tools/validate_pack.py`.

The first omitted test fails at task 001 because `tools/oracle_eval.py` lacks
`sum_nested_lte`. Applying the repository's supplied D5 patch in a disposable
copy makes the test pass; its success message still says “all 19 task seeds”
although it iterates all twenty.

The second omitted tool fails before validation because it expects nineteen
task directories and tasks 002–020. The checkout contains twenty. This is a
new count-and-scope drift, not a failure of the official current suite. Because
the source repository is read-only under this roadmap, Eosphorus records the
correction rather than editing ERBA.

### 4. The appropriate general rule is public determinacy, not oracle disclosure

Eosphorus adopts a narrow test: candidates with the same supplied public view
should not receive opposite scores when the result is claimed to measure that
view. `PublicCriterion.lean` proves that a score computed from a public view is
determined by it, and that one publicly indistinguishable pair with opposite
scores refutes determinacy. Its pool example formalizes the `40/35/15` and
`39/36/15` counterexample. The Python companion finds such conflicts in a
bounded supplied list.

The theorem does not choose the right quota, authenticate a criterion, forbid
secret tests, prove global determinacy from a finite sample or require
publication of sensitive configuration. A prior commitment, trusted audit or
property-based interface can bind a hidden evaluator without disclosing its
cases.

## Eosphorus disposition

Adopted with limits:

- Chapter XI now distinguishes a hidden answer key from a missing public rule.
- The hidden-mark exercise asks whether a score measures stated compliance,
  intended-configuration recovery or fixture agreement.
- `public_criterion.py` and six tests report opposite hidden outcomes within a
  supplied public-equivalence class.
- `PublicCriterion.lean` adds four named results and six concrete examples.
- The D5/D6 findings, task-001 provenance limit and passing official sweep are
  retained alongside the new stale-validator finding.

Not adopted: oracle secrecy as itself defective, public target values as
always mandatory, the five alternatives as operationally safe, canonical
fixture success as unfamiliar-model performance, the official passing suite
as proof that every repository test or tool passes, or the task-001 completion
bytes as an authenticated historical original.

## Reproduction and checks

In a clean disposable archive of the exact ERBA pin:

```text
60 task files against reports/SHA256SUMS
PASS 60/60

20 canonical baseline hashes against oracle commitments
PASS 20/20

20 canonical repairs / protected overlap / one-edit deletion
PASS 20/20 / 0 overlaps / 0 redundant edits

bash scripts/run_all_tests.sh
PASS full validation and seven official direct tests

python tests/test_task_pack.py
FAIL ValueError: Unknown invariant op: sum_nested_lte

patch -p1 < hardened_patch/D5_aux_oracle_eval.patch
python tests/test_task_pack.py
PASS, with stale “19 task seeds” message

python tools/validate_pack.py
FAIL expected 19 tasks, found 20
```

Destination checks before publication:

```text
python -m unittest discover -s tests -v
PASS 150 tests

python inquiry.py
PASS

python corroboration_scope.py
PASS

python telemetry_bounds.py
PASS

python integration/progress.py
PASS 31 snapshots / 3,042 paths / 1,716 read / 1,326 open

bash formal/check.sh
NOT RUN LOCALLY: Lean executable absent; require the hosted Lean 4.19.0 gate
```

Hosted branch verification:

```text
GitHub Actions run 50219813005 at 9edb9bb
examples PASS; formal FAIL at the new composed-view proof before lambda reduction

correction dc6dc3d replaces rewriting with congrArg

GitHub Actions run 50219981719 at dc6dc3d
examples PASS
formal PASS with Lean 4.19.0, warnings as errors and the sorryAx log gate
```

The failed proof attempt is retained in branch history. It did not reach
`main`. The corrected comparison is exactly fourteen Eosphorus paths, three
commits ahead of the matching destination start and zero commits behind.

## Separate surfaces and remaining questions

This checkpoint counts seventy fully read default-branch paths and no partial
paths. It reviewed no additional release, branch, public site, linked archive
or accessible conversation. None is silently included in the path count. No
private source or locator was written to GitHub.

Unresolved:

1. What public property or prior commitment supplies each exact hidden target?
2. Should an ERBA-1 result be labeled fixture recovery, goal satisfaction or
   both, and which task-level discriminator supports that label?
3. Will the D5 evaluator, stale “19” messages and nineteen-task validator be
   corrected in a later ERBA revision while preserving this pin?
4. Task 001's historical seed identity remains unresolved.
5. No external registration, real-model matrix or finalized registered
   analysis has been supplied in this fixed source.
6. An independent human should review whether the five alternatives truly
   satisfy the intended public goals and whether sensitive-target governance
   needs a confidential but prior criterion.
7. Branches, releases, linked archives, sites, conversations and unknown
   private archives remain outside this bounded snapshot.

## Next checkpoint

Begin `FID-001` at Fidelis
[`57c94ff`](https://github.com/LadyElinor/Fidelis/tree/57c94ff78cecd0feb48dbb22e557842a82d22e0d).
Read positions **1–28 and 30–60**, exactly fifty-nine open paths: `README.md`
through `integration/tests/test_workspace.py`, then
`packages/aconstellation/.gitignore` through
`packages/attest-agent-conlang/tests/test_properties.py`. Position 29,
`package.json`, is already credited to BA-002 and must not be counted again.
Reconcile the monorepo governance and dependency boundaries with the embedded
attestation language, adversarial corpus, reference implementation and
property tests. Seek counterexamples to provenance, signature, gap-ledger and
component-sync claims. Preserve the component pins and distinguish vendored
copies from independent sources.
