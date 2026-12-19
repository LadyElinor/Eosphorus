# Two appointments (invented case · TIME-001)

Two registers name the same person in two offices. An independently
verified instrument places the effective start of A at tick 0 and its
effective end somewhere from 2 through 8. A second instrument puts the
effective start of B somewhere from 3 through 7 and its end at 9. Both
offices are stipulated to be continuous through their inclusive endpoints.

| Admissible history | A | B | Common tick? |
| --- | --- | --- | --- |
| Early handoff | 0–2 | 7–9 | No |
| Concurrent service | 0–8 | 3–9 | Yes |

The two histories equally satisfy the supplied bounds. A graph showing
both offices in one reporting period cannot choose between them. Nor can
the analyst's convention of selecting a midpoint. Ask for the effective
end of A and effective start of B, or a record proving presence in both
roles at the same relevant time.

If the instruments actually only report the dates on which they were
filed, even these bounds are not established. If they establish that
B took effect only after A ended, the concurrent history is excluded.
If they show overlapping mandates, ask separately whether the person
took part in the disputed decision, had power over it, was recused or
was under a duty to disclose. Overlap can be relevant without proving
any breach.

[Executable classifier](../temporal_overlap.py) ·
[Formal limits](../formal/TEMPORAL_OVERLAP.md)
