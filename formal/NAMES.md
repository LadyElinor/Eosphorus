# When a checked name travels

In [Whose Thursday was it?](../cases/names.md), a thread number identifies correspondence. Authorship requires separate evidence. Here we ask what follows **if** the evidence about shared authorship is sound.

In [Names.lean](Names.lean), let a assign the actual person to each mention and b assign a proposed person. Both functions are total. A person here is a distinct identifier. Two people can share a printed name.

- **relabel** proves that any injective change of identifiers preserves every answer to “same person?” A swap may change every answer to “who?”
- **anchored** proves that one correctly named mention per actual person suffices if b keeps every actual person’s mentions together. For any mention, take its checked companion. The reference assigns them the same person, the proposal keeps them together, and both agree on the companion. Hence they agree on the mention. This direction needs no separate assumption against merging.
- **uncovered** gives a converse when a fresh identifier is available. Replace one wholly unchecked group’s identifier everywhere with the unused one. Every checked name and every pairwise equality survives, yet the assignment differs. A closed roster with a known bijection can rule out that construction.

[Five examples](NamesCases.lean) check a swap, a merger and a split that preserves all the checked names. Run `bash formal/check.sh` from the root.

## Where the inference stops

The check on coverage ranges over **actual people**. Sampling one record per proposed group could miss an entire person inside a mistaken merger. The theorem cannot establish that the sample is adequate. The [historical scorer](../integration/notes/GR-001.md) compares selected cross-document pairs, allows spelling matches for review and can miss occurrences. Its score cannot supply the theorem’s hypotheses. Nor does correct identification establish consent, the truth of a report or authority to act.
