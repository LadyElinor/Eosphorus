# LEAD-DISPOSITION-001 · Parent progress and exact questions

An advanced case may contain an explicitly unresolved question. Case-level
coverage and associated finding IDs do not by themselves establish that an
individual question was addressed, let alone answered. The receipt binds a
case, question and exact revision, with a checked disposition. The Python
model distinguishes missing checked receipts, explicit open and contested
states, uniform terminal labels and incompatible current labels. Repeated
identical labels are not new evidence.

The Lean model defines a terminal resolution as support or exclusion with a
matching checked receipt and agreement among all matching checked receipts.
It proves exact-receipt necessity, uniqueness, rejection of stale revision and
unchecked receipts, and incompatibility with a conflicting checked receipt.
A concrete same-case sibling counterexample refutes inheritance by case ID.

The check flag is an external premise; neither model derives truth, evidence
independence, authority, completeness of the roster, nor the currentness of
the supplied receipt set. It cannot decide lawful closure. A single finding
may warrant answers to several questions if each binding is justified.
Superseded receipts need a separately justified temporal disposition; do not
discard history to manufacture unanimity. An empty roster does not establish
that no questions exist. A bounded case may lawfully close with open questions,
without implying that inquiry must continue indefinitely.

Run `python3 -m unittest discover -s tests -p test_lead_disposition.py -v`
and the full `bash formal/check.sh`. Eight tests include every subset of four
checked verdicts with unrelated and unchecked distractors, in both orders.
