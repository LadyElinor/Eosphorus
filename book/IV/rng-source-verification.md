# Independent source-byte check of one reported RNG match

December 28, 2026. This is a targeted replication of a publicly identified lead, not an independent discovery, blind screen, population estimate, or finding about personal intent.

Blacklight identifies a numerical sequence in the 2026 PLOS One paper [Assessing lactate stability at the minimum lactate steady state velocity in male trained middle-distance runners](https://doi.org/10.1371/journal.pone.0344573), §3.2 and Figure 1. The paper describes oxygen uptake measured for fifteen participants. We independently downloaded the public source XLSX from [Zenodo 17702665](https://doi.org/10.5281/zenodo.17702665), via the record API and its advertised file URL. Repository MD5 matched c90a2d00b91f130101d9f652541a5368; file SHA-256 5563e24001141846fafda7b7ae9c8d0ba00911da99d804a9f1c3cf6c24017281. The public file is not redistributed.

We extracted Sheet1 B2:B16, labeled VO2_3000 (L/min). With NumPy 2.3.5, the published auditor's specified legacy RandomState(42), normal sequence scaled by 0.25 and shifted by 3.58 matched all 15 values to absolute tolerance 1e-13 (maximum 4.884981308350689e-15; equality to 12 decimal places). Negative controls using legacy seed 43, the modern default RNG with seed 42, and a one-place cyclic shift each matched 0 of 15. The recipe was specified before retrieving values, but taken from the auditor, not prospectively discovered. No p-value estimated because the audit selection and search space are not independently characterized.

This verifies the numerical match in the exact downloaded deposit. It does not determine who introduced it, whether it was an erroneous deposit, simulation, placeholder, or intentional falsification; whether independent experimental records exist; or whether other columns, analyses, or findings are reliable. The paper is exercise physiology, not Alzheimer's research. No generalization to either field warranted. The next record is the original instrument export and analysis provenance, followed by author/editor response and revised published disposition.

Run `python verify_rng_source.py "/path/to/MLSS-Full Data.xlsx"` with numpy and openpyxl. The script checks version digest and returns only aggregate match counts.

[Reproduction script](../../research/scientific-correction/verify_rng_source.py) · [Aggregate receipt](../../research/scientific-correction/receipt.json)
