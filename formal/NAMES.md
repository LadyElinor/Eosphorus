# When a checked name travels

In [Whose Thursday was it?](../cases/names.md), a thread number identifies correspondence. Authorship requires separate evidence. Here we ask what follows **if** the evidence about shared authorship is sound.

In [Names.lean](Names.lean), let a assign the actual person to each mention and b assign a proposed person. Both functions are total. A person here is a distinct identifier. Two people can share a printed name.

- **relabel** proves that any injective change of identifiers preserves every answer to “same person?” A swap may change every answer to “who?”
- **anchored** proves that one correctly named mention per actual person suffices if b keeps every actual person’s mentions together. For any mention, take its checked companion. The reference assigns them the same person, the proposal keeps them together, and both agree on the companion. Hence they agree on the mention. This direction needs no separate assumption against merging.
- **uncovered** gives a converse when a fresh identifier is available. Replace one wholly unchecked group’s identifier everywhere with the unused one. Every checked name and every pairwise equality survives, yet the assignment differs. A closed roster with a known bijection can rule out that construction.

[Five examples](NamesCases.lean) check a swap, a merger and a split that preserves all the checked names. Run `bash formal/check.sh` from the root.

## Where the inference stops

The check on coverage ranges over **actual people**. Sampling one record per proposed group could miss an entire person inside a mistaken merger. The theorem cannot establish that the sample is adequate. The [historical scorer](../integration/notes/GR-001.md) compares selected cross-document pairs, allows spelling matches for review and can miss occurrences. Its score cannot supply the theorem’s hypotheses. Nor does correct identification establish consent, the truth of a report or authority to act.

### Counting labels and represented persons

[LabelCounts.lean](LabelCounts.lean) complements the grouping and
anchor results. Its finite two-record count is one precisely when
the two supplied values agree, and two otherwise. Identical printed
labels can represent different canonical persons; different labels
can represent the same person. A three-record counterexample also
shows that equal totals need not establish equal groupings.

The [Python exercise](../label_counts.py) counts rows and exact
nonblank labels and only returns a count of represented entities
for a nonempty supplied roster when every exact row has one checked
assignment and the canonical scheme is checked. An empty supplied
roster has zero represented entities, not necessarily zero persons
in the world. It rejects repeated keys and out-of-scope assignments.
A missing or unchecked resolution leaves the represented count
unknown. These are conditional authorization-independent arithmetic
results: the code does not authenticate records, prove a canonical
scheme sound, establish population coverage, or justify collecting
identities. The Lean model is a two-/three-record abstraction, not
a proof of refinement of the Python implementation.

### Missing and conflicting primary identifiers

[IdentityEvidence.lean](IdentityEvidence.lean) formalizes an explicit,
conservative admission policy. Its scope check includes identifier
namespace, role and relevant time. A checked primary match plus a
compatible checked label permits primary admission. A verified missing
primary permits alternate admission only with checked exact alternate
evidence and compatible label. A checked conflict in scope remains a
conflict even if both secondary checks succeed; an unchecked identifier
does not become missing. The finite boundary theorem characterizes
admission in every Boolean/status combination. A counterexample shows
that a gate which has discarded the primary status cannot distinguish
two otherwise identical inputs.

The [Python gate](../identity_evidence.py) exercises those same
distinctions, including invalid inputs. This is not a refinement proof,
a claim that an identifier scheme is sound, an identity discovery method,
or a rule requiring any particular identifier in every domain. The
status of a field is itself an evidence question. A later authenticated
correction can change the input classification; preserve the history.
A disputed assignment is neither a finding of culpability nor grounds
alone to deny necessary care. Privacy and authorization govern whether
any identity inquiry is appropriate.
