# A checked annotation must reach the record that uses it

[Python model](../annotation_binding.py) · [Lean model](AnnotationBinding.lean) · [Cases](AnnotationBindingCases.lean) · [Book III](../book/III/12-receipt.md)

A filing label locates candidates; it does not establish the person, office,
role or revision to which the annotation belongs. An invented dated annotation
also has an earlier start and end, a resumption, and an observation date. This
model requires the same full key and the chronology start ≤ end < resumption
≤ observation. Different conventions (for example, inclusive service intervals)
can need different inequalities.

The Python gate returns unknown for no matching candidate. It rejects an
invalid singleton and multiple candidates, including exact repeats, until a
separate reconciliation establishes what can be collapsed. A deliberately
inadequate short-key dictionary silently keeps the last row. With a valid and
an invalid annotation in the same bucket, its result changes on reversing
their order, even though a separate binding checker rejects the invalid row.

| Lean result | Scope |
| --- | --- |
| `selected_is_bound`, `selected_identity` | Any selected annotation satisfies the full supplied key. |
| `selected_chronology` | A selected annotation obeys the resumption bounds. |
| `no_annotation` | Empty input returns no annotation. |
| `valid_singleton` | The exact valid singleton is returned. |
| `duplicate_short_key_rejected` | Two candidates for the same short key are rejected in either order. |

The Lean model uses natural-number identities and times; Python additionally
checks nonempty text and integer types. Lean returns none for all failed
selection states; Python distinguishes missing from a rejected candidate.
Nine examples and six Python tests exercise those boundaries. No
machine-checked correspondence between the implementations is claimed.

**Strongest objection.** If a trusted upstream stage validates the full row
and binds a uniquely normalized output to it, the renderer need not rerun
the whole source review. It still needs evidence that its input is that
validated output. Digest equality alone establishes neither authentic custody
nor the meaning of the source. Exact duplicates may be harmless when verified
and intentionally collapsed. Source authentication, actual tenure, overlapping
offices, authorization and necessity of re-review remain separate.
