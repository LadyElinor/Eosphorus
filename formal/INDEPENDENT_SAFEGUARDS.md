# Independent safeguards for formation and continuing duties

**Status:** research-only evidence boundary, 23 December 2026. Companion to
[The lamp by the door](../book/06-the-lamp-by-the-door.md).
The five residual vulnerabilities were exposed by the Unfinished Commonwealth's
formation experiment at revision `4e986376a0738df3cbee8485a500796db47d8c2a`.
Its original gate accepted false underlying attestations. This extension does
not make hidden events observable by definition.

| Residual vulnerability | Required complementary channels | Material binding |
| --- | --- | --- |
| Concealed coercion | Participant-controlled protected route; independently observed safety/exit conditions | Exact offer/consent conditions and proposal revision |
| Captured reviewer | Independent appointment/control registry; separate conflict review | Exact mandate, reviewer, relevant reliance classification and decision |
| Fabricated independent claim support | Primary proposition evidence; independent validation | Exact public proposition and its context, not a reputation or spiritual testimony |
| Hidden dependent costs | Independent affected-person discovery; protected-cost reconciliation | Exact roster, obligation/resource/unit, cost, separately earmarked available coverage |
| Forged fulfillment receipt | Beneficiary or protected representative; independent delivery ledger | Due episode, obligation and actual delivery records and quantities |

The reviewed institution cannot supply its own independence merely by printing
two labels. In the supplied registry all channels must have nonempty production
roots and controlling lineage, distinct source IDs, mutually disjoint lineage,
and no overlap with the reviewed lineage. Both roles are mandatory. Additional
enrolled channels must also be accounted for. This deliberately conservative
rule can hold a legitimate case: use a safe alternative intake, not a waiver.

## Technical contract

- Obtain an expected policy digest from a separately controlled, protected
  anchor service, not from the packet under review. Enroll channels and roles
  via a separately governed process. The policy commits to the exact target,
  all channels, roles, lineages, journal digests and validity windows.
- A target includes a kind, opaque scoped identifiers and a SHA-256 digest of
  the exact material evidence being assessed. The journal digest covers the
  channel identity, every ordered observation, its artifact digest, target and observation tick.
  Reject artifact digest reuse across channels. Require the complete enrolled journal set, exact expected policy digest,
  exact journal digest, scope and timing (exclusive expiry). Missing,
  malformed, substituted, future-dated or expired evidence cannot clear.
- Every enrolled journal must contain observations and all must support. A
  material uncertain or adverse observation blocks even when a later positive
  follows it. It cannot be deleted from a pinned journal without invalidating
  the pin. A policy explicitly carrying an unresolved finding digest blocks review. A protected service must preserve and link prior unresolved findings
  across new revisions, renewals and appealed corrections; that cross-epoch
  history migration is not implemented here.
- The cost roster must equal the keys of the coverage lines without duplicate
  keys or allocation IDs. Required amounts must be positive and no greater
  than checked earmarked available amounts in the same resource/unit. An empty
  roster requires both enrolled roles to attest that exact record; it does not
  prove global completeness. Unique allocation IDs reject obvious double
  pledges, not concealed aliases or shared funding behind different IDs.
- Actual observed delivery (not promised or dispatched quantity) must meet the
  positive required amount, and both enrolled channels must corroborate the
  exact obligation and delivery record. A disputed or missing receipt leaves
  the original obligation open. Nonquantitative care needs an appropriate,
  separately defended acceptance criterion; do not substitute an arbitrary
  token amount for the duty.

The implementation stores no identities or sensitive beliefs. The caller
should use scoped opaque references and minimize collection. Hashes are
commitments, not anonymity; do not hash guessable personal details and publish
them. A person's refusal to disclose must not be construed as wrongdoing or
used to withhold necessities or to suppress private practice. Review blocks
institutional reliance/closure, not personal freedom.

## Verification

`independent_safeguards.py` implements the intake and finite kernel;
`IndependentSafeguards.lean` proves necessary conditions on the projected
kernel, coverage and delivery. The Lean model does **not** prove SHA-256
security, source authentication, external registry truth or that all relevant
observations or dependants were discovered. In particular, a policy pin is not
a signature, and obtaining both the purported pin and policy from an
untrusted party cannot establish authenticity. The anchor service itself is
a deployment prerequisite, not an implemented service.

Run from the repository root:

```sh
python safeguards_experiment.py
python safeguards_mutations.py
python -m unittest discover -s tests -v
bash formal/check.sh
```

The synthetic oracle includes 120 case runs: 115 match their specified outcomes
and five intentionally indistinguishable complete-collusion cases remain
unresolved as real-world hazards (the checker passes their identical inputs).
There are 2,400 kernel, 240 admission, 11 cost and 25 delivery profiles, separately compared
to Lean. Twelve deliberate weakened implementations are challenged by the oracle.
This is a deterministic adversarial simulation, not an estimate of field
performance or a population study.

**No promotion to authority.** No result grants a mandate, permits an action,
establishes anyone's spiritual status, or cancels a duty by itself. Independent
channels, secure anchor distribution and protected participant access must
exist in reality; a fully captured intake, false trusted registry, complete
collusion or omitted person not discovered by either channel can still fool
the model. Observe actual exit conditions and restore essential services when
necessary; do not collect more intimate data to make a score look complete.
