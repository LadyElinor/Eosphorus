# The old green card

The laboratory keeps two machine receipts for the same small calculation.

- The older card names contract v1, archive digest `old`, payload digest `p`
  and a successful v1 verifier.
- The newer card names contract v2, archive digest `new`, the same payload
  digest `p` and a successful v2 verifier.

Version 2 added controller and scope fields that v1 never recorded. The live
gateway therefore rejects the old card. During migration, one clerk proposes
changing its version label to v2. Another proposes deleting it because it is
“invalid.”

Neither proposal follows. Relabeling hides the contract that actually checked
the card. Deletion turns a current compatibility decision into destruction of
the historical record. Retain the old bytes and its v1 decoder, mark the card
inadmissible for current action, and keep every claim limited to what v1
actually checked.

Now suppose two builds contain all the same named payload members but their
archive digests differ because package metadata carries different timestamps.
That can explain the difference. It does not make the byte identity equal, and
it does not decide whether a signer, reproducible-build policy or payload-only
comparison required archive equality.

Questions:

1. Which predicate should a live gateway use?
2. Which predicate should an archive search use?
3. What decoder, provenance and custody records are needed before the old card
   becomes historically reviewable?
4. When do equal member payloads answer the real question, and when are exact
   archive bytes decisive?
5. What would justify migration rather than mere retention?

This case is invented. It demonstrates a contract-lineage distinction, not the
truth of any historical result.

