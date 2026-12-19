# A search is not a finding of absence

[InquiryCoverage.lean](InquiryCoverage.lean) models a finite packet of
supplied annotations and inspection of its prefix. An annotation says that
a passage is designated contrary, other, or still unknown for a particular
question. A bounded negative receipt requires complete inspection and no
contrary or unknown annotation. Six named results give the coverage
requirement, contrary and unknown exclusion from a negative receipt, an
empty-observation countermodel, two packets with equal partial observations
and different contrary contents, and a challenge-labelled non-contrary
return. The complete negative rule is deliberately conservative.

The [Python example](../inquiry_coverage.py) allows arbitrary passage IDs,
reordering and repeated visits. Eight regressions distinguish the number of
returns, the role, the distinct IDs, the unread scope and unresolved
annotations. A positive designated lead can be retained before the review
finishes. An empty declared packet licenses only the vacuous statement about
that packet, never absence in an external collection.

Neither model verifies completeness of a real packet or judges whether
a supplied annotation is true, relevant, independent or adequate. They are
not a refinement proof of one another. Exhaustive reading is sufficient
under the modeled labels, not necessary for every actual absence finding:
a sound index, exclusion argument or sampling bound can justify a different,
explicitly scoped conclusion.

Run `bash formal/check.sh` and
`python -m unittest discover -s tests -p test_inquiry_coverage.py` from root.
