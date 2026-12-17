# The three green cards

This case is fictional. A release board receives three receipts for revision 7.

| Receipt | Named target | Result |
| --- | --- | --- |
| A | dependency 10 | built and kernel-replayed |
| B | dependency 11 | built and kernel-replayed |
| C | service 20 | listed by the producer but not replayed |

The producer's larger run exits 137 after writing all three rows. A second run exits zero after writing only receipt A.

Ask separately:

1. Which exact targets have a supplied build and replay receipt?
2. Which outputs are merely listed?
3. Did either process finish successfully?
4. Which receipt matches the proposed release target?
5. Who authenticated the receipts and checked that the formal target matches the release claim?

Cards A and B can remain useful evidence for their own targets despite the first run's failure. They do not verify service 20. The second run's zero exit does not create the missing service receipt. If C later passes replay against the exact revision and inputs, its status can change without rewriting A or B.

Now compare two measurements. In a cold serial build, a bundle takes 620 units while separate modules take 1,884. After a local edit, the bundle takes 939 while the separate layout takes 818. “The bundle is faster” omits the workload.

The [executable model](../verification_scope.py) preserves these distinctions. It cannot authenticate the cards, check a proof kernel or decide whether service 20 ought to be released.

> Keep the green card. Keep its target with it.
