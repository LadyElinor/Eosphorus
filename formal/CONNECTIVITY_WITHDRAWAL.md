# Connectivity after withdrawal — CONNECTIVITY-WITHDRAWAL-001

A graph of recorded relationships is a scoped model, not a demonstrated
network of command. When removing unsupported relationships and removing
their nodes, the largest component may shrink even as its share of the
remaining graph grows.

Invented four-node example: before, A–B–C and isolated D form a component
of size three, with three unordered connected pairs. Remove C and D
and the B–C edge. After, A–B has one connected pair. The largest component
share rises from 3/4 to 2/2, but its share of the original roster falls
to 2/4. No new path has been made by the deletions.

The [Python audit](../connectivity_withdrawal.py) accepts only deletion
of nodes or simple undirected edges, checks endpoints, and gives both
denominators, largest component size and the count of unordered distinct
connected pairs. Empty survivor roster has undefined survivor share, not
zero or one. Repeated and reversed edges are intentionally collapsed for
this topology, never treated as independent evidence. [Tests](../tests/test_connectivity_withdrawal.py)
cover all simple four-node graphs and their deletion-only subgraphs.

The [Lean module](ConnectivityWithdrawal.lean) proves finite-path
monotonicity under a subrelation (also for directed arcs) and a
cross-multiplied component-label counterexample to rate monotonicity with
a changing denominator. It assumes supplied component labels are correct;
it does not verify graph construction or the Python algorithm in Lean.

The strongest objection: a survivor-only fraction answers a legitimate
question about the surviving network, and actual changes in relationships
may include additions, corrected labels and higher capacities. Do not
suppress that fraction. Show both rosters, both counts and the explicit
intervention. If additions occur, this deletion-only theorem does not
apply. A larger connected component still does not establish an actor's
intent, authority, ability to execute or a coherent causal pathway.
Related: [rank and magnitude](RANK_CHANGE.md), [route binding](RouteBinding.lean).
