"""Targeted replication of one published Blacklight lead, not a blind screen or misconduct finding.

Download the public XLSX via the Zenodo record's file link; supply its path.
Does not save or expose participant-level records.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import openpyxl

SHA256 = "5563e24001141846fafda7b7ae9c8d0ba00911da99d804a9f1c3cf6c24017281"
MD5 = "c90a2d00b91f130101d9f652541a5368"
def verify(path):
    b = Path(path).read_bytes()
    assert hashlib.sha256(b).hexdigest() == SHA256, "different dataset version"
    assert hashlib.md5(b).hexdigest() == MD5, "repository checksum differs"
    w = openpyxl.load_workbook(path, read_only=True, data_only=True)
    s = w["Sheet1"]
    assert s["B1"].value=="VO2_3000 (L/min)"
    a = np.array([s[f"B{i}"].value for i in range(2,17)], dtype=float)
    w.close()
    z = 3.58 + .25 * np.random.RandomState(42).randn(15)
    tol = 1e-13
    def count(c):
        return int(np.sum(np.abs(a-c)<tol))
    result = dict(record="10.5281/zenodo.17702665",sha256=SHA256,
                  sheet="Sheet1",cells="B2:B16",tolerance=tol,
                  numpy=np.__version__,matches=count(z),
                  max_abs_difference=float(np.max(np.abs(a-z))),
                  round12_equal=bool(np.array_equal(np.round(a,12), np.round(z,12))),
                  controls={"legacy_seed_43":count(3.58+.25*np.random.RandomState(43).randn(15)),
                            "modern_generator_42":count(3.58+.25*np.random.default_rng(42).normal(size=15)),
                            "shifted_sequence":count(np.roll(z,1))})
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("xlsx");args=p.parse_args()
    result=verify(args.xlsx)
    print(json.dumps(result,indent=2))
    assert result["matches"]==15 and result["round12_equal"] and not any(result["controls"].values())
