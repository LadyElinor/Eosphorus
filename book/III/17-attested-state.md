# What did the word bind?

The build screen said **done**. The message was **signed**. The integration
dashboard said **all-real**. The tripwire was **validated**.

Those words answer different questions. None of them carries its object,
speaker, authority, dependencies or time merely by appearing in a green box.
Power enters through the missing nouns: *which artifact, observed by whom,
under which authority, against which dependencies, for which workload?*

## The observation that did not cross the door

A fictional verification job reads a remote branch. Its shell computes two
values: what an agent reported and what the remote contains. It then starts a
child process to write a receipt. The shell forgot to export the values. The
child therefore writes its defaults.

The check happened. The receipt exists. The observation did not cross the
process boundary. A later reader can verify the receipt's bytes perfectly and
still learn the wrong thing about what the check observed.

This is not merely a programming mistake. It is a small model of an office.
An inspector may see the defect, a clerk may file a form and a council may
receive a summary. Continuity requires a binding between the observation and
the record at every handoff. A performed check is not yet a spent check.

## Six questions before a status travels

Treat a status as indexed by at least six coordinates.

| Coordinate | Question |
| --- | --- |
| Artifact | What exact object was examined or changed? |
| Revision | Which version and dependency state? |
| Actor | Who made the report, and how was identity authenticated? |
| Authority | By what right could that actor approve or act? |
| Workload | What operation and environment were actually exercised? |
| State | What property was observed: built, signed, validated, integrated, delivered? |

Agreement on the final coordinate does not imply agreement on the first five.
Two systems may both say `done` while naming different branches. A signature
may authenticate an origin without granting authority. An integration may be
present and exercised without validating its judgment. A validation may cover
a detector while the baseline on which it depends has gone stale.

## Attestation is a relation

An attestation should therefore be read as a relation:

> At time *t*, verifier *v*, using method *m*, observed property *p* of
> artifact *a* at revision *r* under dependency state *d* and workload *w*.

The ordinary-language label is a view of that relation, not its replacement.
A receipt warrants a later claim only if the decisive coordinates are bound
and the observed value actually entered the receipt. A digest can show that a
record did not change after it was made; it cannot supply a value that never
entered the record.

This also disciplines the word **independent**. A human-readable verifier
description is an assertion about a path. Independence requires facts about
credentials, hosts, operators, source ancestry and failure modes. Logging the
description makes it challengeable. It does not prove it.

## The strongest objection

Must every minor status carry an enormous proof object? No. The relevant
coordinates depend on the consequence. A local editor may need only a file and
save result. A production authorization may need an authenticated actor,
current authority, exact revision, dependency closure, installed artifact and
recovery receipt.

The answer is not maximal paperwork. It is proportional binding: preserve the
fields that could reverse the downstream decision. If a field cannot matter,
omit it openly. If it can matter, a generic status word must not erase it.

## A proposed article on attested state

1. No public status shall travel farther than the object and scope it binds.
2. Authentication, authorization, validation, integration and delivery shall
   remain separately reportable states.
3. A check whose result did not enter its receipt shall not be credited to the
   receipt.
4. A passing aggregate shall identify the named checks it actually passed and
   preserve material failures, skips and unavailable evidence.
5. A runtime label such as `all-real` shall state whether it means import,
   presence, exercised behavior or a conjunction of these. It shall not imply
   independent corroboration or certified judgment without separate evidence.
6. Anyone relying on a status shall be able to discover its revision, target,
   verifier, dependency state, workload and unresolved limits in proportion to
   the consequence.

The rule is modest: do not ask one adjective to carry a whole chain of
responsibility.

