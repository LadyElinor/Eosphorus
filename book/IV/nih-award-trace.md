## NIH award trace — follow-up, December 28

We queried the [NIH RePORTER v2 project search API](https://api.reporter.nih.gov/) using the three PubMed grant numbers and fiscal years 2006–2026, then K99AG031293 separately. Both responses returned all rows (20 and 1), 21 unique application IDs. All returned recipient organizations were University of Minnesota. This supersedes the earlier note that the project register did not give amounts. These are fiscal-year award_amount fields, not payments, losses, amounts spent on the specific paper or an audit of every related grant.

| Core grant | Fiscal years returned | Contact PI | Records | Award amount sum | Scope |
|---|---|---|---:|---:|---|
| K99AG031293 | 2008 | Sylvain E. Lesne | 1 | $80,975 | Aβ*56 mechanism, mentored phase |
| R00AG031293 | 2010, 2011, 2012 | Sylvain E. Lesne | 3 | $693,236 | Aβ*56 mechanism, independent phase |
| R01AG044342 | 2014, 2015, 2016, 2017, 2018 | Sylvain E. Lesne | 5 | $1,527,018 | Soluble alpha-synuclein and AD pathology |
| T32GM008471 | 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017 | TIMOTHY J EBNER | 12 | $3,515,817 | Broad neuroscience predoctoral training; not attributable to one paper or Lesné |

K99/R00 same serial: $774,211 in four returned records; R01: $1,527,018. These three distinct activity/number records sum to $2,301,229, not a finding of wrongfully obtained or spent money. The separate training award totaled $3,515,817 across twelve returned years and must not be attributed to this specific study or investigator. The absence of a 2009 K99 record in this query is unresolved, not zero funding. The 2006 paper predates these awards; the records establish support associations with later work, not that 2006 evidence caused each award.

Primary **application IDs**: 7530607, 8138213, 8144811, 8309976, 8758984, 8925757, 9057935, 9268544, 9479660, 7079311, 7253097, 7434056, 7645024, 7867843, 8076369, 8290348, 8472791, 8672646, 8869006, 9064152, 9304225. Query payloads, response hashes, and normalized award register preserved; source records remain at NIH. Next: review each abstract and award/renewal justification, compare reported publication outputs and distinguish actual award reliance, paid money and remedy.

[Normalized award register](../../research/scientific-correction/nih-awards.csv) · [API request receipt](../../research/scientific-correction/nih-query-receipt.json)
