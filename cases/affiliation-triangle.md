# The two triangles

*Invented exercise; not about any actual organization.*

Three offices A, B and C appear in a quarterly affiliation index.
The published graph has three undirected lines, each weight 1.

- Register J: affiliation 1 lists A, B and C.
- Register S: affiliation 1 lists A and B, affiliation 2 lists A and C,
  and affiliation 3 lists B and C.

1. Recover the pair weights from each register. Can you distinguish them
   from the weighted graph alone?
2. Withdraw affiliation 1. Which pairs disappear? Why?
3. If instead AB has a second affiliation, does the withdrawal erase AB?
4. For a separate five-member affiliation, count pairs, supporting
   pair-affiliation incidences and underlying affiliations.
5. What evidence would you seek before calling any of these relationships
   an actual common meeting, delegated decision, or unauthorized act?

The pair weights are identical in J and S. J loses all three lines;
S loses only AB. A second AB affiliation preserves the link, even though
it was touched. Five members yield ten pairs from one affiliation.
None of the weights establishes a conversation, joint command, loss
or misconduct. The register might be incomplete or mistaken.

A pair projection is a valid answer to a pairwise question at the
declared scope. It ceases to be enough if the question requires group
membership, overlapping dates, provenance, causal evidence or authority.
The [Python model](../affiliation_projection.py) and
[Lean guide](../formal/AFFILIATION_PROJECTION.md) retain those limits.
