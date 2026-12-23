# What can revive an old approval?

[Case](../cases/dispatch.md) · [Proofs](Dispatch.lean) · [Dispatch examples](DispatchCases.lean) · [Commonwealth comparison](../integration/notes/CW-006.md)

This is a proposed additional check at dispatch for one fixed act and revision. The upstream P1.1 procedure has its own rules. A different method requires separate authorization outside this model.

Assume one ordered history. The evidence version increases on every change classified as material. A note leaves it alone. A proper authorization clears exactly the current version. The sending desk checks a completed opportunity for the current version, that clearance, an independent stay flag and whether the act has already been sent. It records a successful dispatch in the same step. A stay leaves clearance intact. Revocation removes clearance. Lifting a stay restores no clearance by itself.

| Result | What it establishes |
| --- | --- |
| `blocked` | Start without clearance at version k or higher. If every authorization in a finite continuation is older than k, the file ends without clearance and the sent flag is unchanged. |
| `after_change` | After a material change, any sequence containing only authorizations for the pre-change version or earlier leaves the sent flag unchanged. |
| `stay_survives_review` | Even immediate approval for the right version cannot clear an independent stay. |
| `sent_persists` | No sequence erases a prior dispatch. |

The induction in `blocked` keeps the version at or above the initial bound. Each old approval therefore fails the equality check even if it arrives after several changes. Apply the argument to any prefix to test intermediate attempts. The examples also reject an approval sent ahead of its version, then show what permits release.

## Where the argument can fail in practice

If a clerk labels a decisive warning as a note, the first example permits dispatch. If the sending desk reads an old copy or another channel can act between the check and the send, the single history assumption fails. Identify who controls classification and ordering. Test simultaneous arrivals, delayed notice, independent challenge and the cost of unnecessary holds before relying on this proposal.

The model assumes authorized events and reliable versioning. It supplies no policy for choosing a deadline, rule for weighing evidence, guarantee of eventual release or proof of receipt. Revocation here removes one clearance. Supplying any later authorization requires an independent source of power.

## Who could answer?

For a single fixed act, person and claim, `dispatch_requires_opportunity` covers every false-to-true send transition. Material change clears both records. Handoff removes authorization while retaining the clock and opportunity. A response is timely through the deadline. Authorization alone cannot send even after a fresh signature. A trusted record event supplies the whole interval assessment, including independent intake coverage and unresolved objections. A wrong-version record fails closed. A lost channel requires a new adequate interval.

The dispatcher assumes honest event ordering, correct classification of material changes, accurate access and disposition evidence, and a policy-set positive minimum. It cannot discover an omitted resident or establish a reasonable duration. A larger system must check every affected person. The temporary intervention is separate and never sets ordinary clearance. Its output identifies duties and a cutoff. The proofs cannot cause an official to perform those duties.

The historical [P1 comparison](../integration/check_dispatch.py) retains the original version pins. The stricter Commonwealth simulation is in [AnswerableEpisode](https://github.com/LadyElinor/unfinished-commonwealth/blob/main/commonwealth/answer_dispatch.py).
