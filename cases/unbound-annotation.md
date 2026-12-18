# The note beside the wrong name

*An invented case, not a claim about a historical filing or public official.*

A clerk has two records with one short filing label. One annotates the
correct person's previous service and resumption. Another annotation has
the same label but names a different person and dates the resumption after
the observation. A checker correctly rejects the second annotation. The
report generator, however, creates a dictionary of the notes by the short
label without using the checker.

The second note wins if it comes last. Reverse the input and the first
wins. Neither order resolves the disagreement.

1. Which identity, office, role, revision and source did the reviewer check?
2. Which annotation reached the displayed report?
3. Could the checked and displayed objects differ while every test of the
   standalone checker succeeds?
4. What would make a duplicate safe to collapse?
5. Which earlier decisions relied on the wrong annotation, and how can
   correction reach their recipients?

Keep the result unknown when the note is absent; do not infer that the
person served continuously or never held office. Reconcile ambiguous
candidates without delaying any independently justified urgent protection.

Try `python -m unittest discover -s tests -p test_annotation_binding.py -v`.
The [formal boundary](../formal/ANNOTATION_BINDING.md) checks the narrow
projection invariant, not historical authenticity or the right to exercise
the office.
