# Who initiated the request? · ORIGIN-001

The model distinguishes a request's public endpoint (issuer, beneficiary,
subject and date) from its origin: independently initiated with respect to
beneficiary solicitation, solicited by the beneficiary, or unknown.
The [invented case](../cases/the-request-that-came-back.md) supplies two
histories with the same public endpoint and different origins. In both,
the request can have a substantive basis.

[RequestOrigin.lean](RequestOrigin.lean) proves that no classifier of the
endpoint alone returns the correct origin in both histories. A checked
origin observation for another endpoint, an unchecked observation and
missing evidence leave the origin unknown; a checked matching observation
returns its supplied classification. The word checked is a premise, not
proof that the evidence is true. Request identity may require a stronger
identifier, authenticated version, scope and lineage in a real system.
No theorem equates solicitation with coercion, falsehood or illegality,
or independent initiation with merit. Mixed initiation, multiple
beneficiaries, disputed chronology and changing requests need richer
models.

Run `python3 -m unittest discover -s tests -p test_request_origin.py -v`
and `bash formal/check.sh`. These are parallel synthetic examples, not
a proof of implementation equivalence or of anyone's actual motives.
