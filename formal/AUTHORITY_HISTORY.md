# Authority at the time asked

`AuthorityHistory.lean` treats insertion, revocation and expiry as supplied
times. Three results show that a future insertion is inactive at an earlier
query, retaining that record cannot remove an older active candidate, and
revocation applies at its recorded instant. Five finite examples cover the old
grant, the gap and the replacement.

This is a temporal consistency rule, not an authority service. It does not
authenticate the journal, prove that no record was omitted, establish a
clock, authorize an act or decide whether either grant was legitimate. The
uniqueness theorem assumes the supplied list and the one-active-record
condition; an implementation must test both rather than selecting the newest
record globally.
