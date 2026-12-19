# Passage accounting

An inspection is a charged visit to a passage ID. This is a useful
operational measure, but it is not generally the same as length, time,
money, comprehension, source independence, or truth.

[PassageAccounting.lean](PassageAccounting.lean) proves five initial narrow
statements: equal visit count need not imply equal supplied unit cost;
a repeated visit contributes its cost twice; two specified partitions
have equal respective flattened content; the passage-hit ranking
reverses on exchanging the partitions; both comparisons have equal
content-atom lengths. The partition example counts all visited packets
as designated targets, with no distractors or repeated packets. It
does not claim equal *passage* budgets in the two partition comparisons.

[The Python receipt](../passage_accounting.py) additionally handles
repeat IDs and distinct supplied content labels. It charges repeated
visits, rejects undefined references and negative or noninteger costs,
and keeps coverage labels separate from target hits. A stable content
label depends on a separately justified annotation scheme. The code
neither infers semantic equivalence nor authenticates the text. There
is no implementation refinement proof, and equal content lengths are
not equal human effort. A fixed segmentation and equal visit count
are still defensible for a question explicitly about that interface.

## Original and extract coordinates

The four additional Lean results distinguish identical local review
coordinates under different supplied page maps, empty review, out-of-range
coordinates and repeat-visit invariance. Both models use one-based physical
page indices, not printed page labels. The Python check additionally
validates exact integer bounds on every supplied coordinate and returns
distinct original pages. It allows reordered and duplicate source pages.
The Lean model treats absent local coordinates as unresolved and does not
validate the supplied original page range; it is not a refinement proof.

A map must refer to an independently bound original version and extract
version. It must be established that each mapped page preserves the
relevant entire original page, not merely that its printed label or
parent document ID matches. Cropped, redacted, image-only or text-only
representations may require region or representation-specific coverage.
Neither a hash nor a page map alone proves authenticity, inspection,
comprehension, or truth. A full original may still be available for direct
inspection, making a mapping unnecessary for that direct review.

Run `python -m unittest discover -s tests -p test_passage_accounting.py -v`
and `bash formal/check.sh`.
