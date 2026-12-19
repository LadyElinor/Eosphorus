# Which two witnesses?

A route lists the origins needed for one account to bear on a particular claim. Include the record that supplied the name. Use a common identifier for copies. If an origin is unknown, leave the comparison open. An empty list would pass the disjointness check vacuously.

[Witnesses.lean](Witnesses.lean) asks two different questions. **pair** looks for one route on each side with no listed origin in common. **pooled** compares the union of all origins on one side with the corresponding union on the other.

- **pair_iff** gives the exact witness condition for the search.
- **pool_sufficient** shows that disjoint pools suffice when each side has a route. The converse fails. A copied account may overlap even when another account stands apart.
- **more_routes** preserves an existing pair when the old routes stay fixed. New evidence that changes who held an office may invalidate a route. Rebuild it before applying the result.
- **common_origin** rules out a pair when every route on both sides needs the same origin.

[The examples](WitnessCases.lean) include a second trap. Suppose any two of three records A, B and C can establish a claim. Withdrawing any single record leaves a route. Yet AB, BC and AC overlap in every pairing. Surviving each single withdrawal is weaker than having two disjoint routes.

These are statements about supplied lists. Unknown common control, an omitted witness or a false directory can defeat the interpretation. Disjoint origins imply neither statistical independence nor truth. Run `bash formal/check.sh` from the root. See [the comparison](../integration/notes/GR-002.md) for the difference between this test and the two reports produced by the reasoner.

## A bridge is not an identity

**bridged_overlap_not_transitive** gives three routes with known origins
X, X+Y, Y. The middle route overlaps both, but the outer routes have no
listed origin in common. **no_exact_bridge_partition** proves that no
assignment of one family ID per route can represent all three pairwise
observations exactly. Equality of family IDs is transitive. Shared
listed origin is not.

[The overlap exercise](../lineage_overlap.py) therefore preserves each
pair's listed intersection and separately reports connected families for
a conservative common-dependence sensitivity. Empty lineages stay marked
as missing, and even nonempty disjoint lists do not certify independence.
Neither theorem verifies the provenance input or Python implementation.
