"""Mutate one guard at a time in isolated scratch copies, never tracked code."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil, subprocess, json, sys

ROOT=Path(__file__).resolve().parent
SOURCE=(ROOT/"outcome_integrity.py").read_text()
MUTANTS={
    "ignore outcome floor": ('_require(body["outcome"] >= self.spec.threshold, "observed outcome below objective threshold")','pass'),
    "ignore root overlap": ('_require(prior.isdisjoint(roots), "shared ultimate control or evidence ancestry")','pass'),
    "ignore manifest": ('_require(body["manifest"] == self.spec.manifest, "live manifest changed; fresh policy required")','pass'),
    "ignore measurement disagreement": ('_require(max(measurements) - min(measurements) <= self.spec.max_disagreement,\n                 "outcome measurements disagree")','pass'),
    "ignore exact endorsement": ('body["observations"] == digest(sorted(digest(e) for e in packet["observations"])) and','True and'),
    "ignore measurement root distinctness": ('body["measurement_root"] not in measured_roots','True'),
}

def run():
    outcomes={}
    for name,(before,after) in MUTANTS.items():
        assert SOURCE.count(before)==1,name
        with TemporaryDirectory() as tmp:
            target=Path(tmp)
            for fn in ("frontier_warrant.py","frontier_mediator.py","frontier_adversarial.py","outcome_integrity_experiment.py"):
                shutil.copy(ROOT/fn,target/fn)
            (target/"outcome_integrity.py").write_text(SOURCE.replace(before,after))
            (target/"cases").mkdir()
            shutil.copytree(ROOT/"cases/outcome-integrity",target/"cases/outcome-integrity")
            p=subprocess.run([sys.executable,"outcome_integrity_experiment.py"],cwd=target,capture_output=True,text=True,check=True)
            rows=json.loads(p.stdout)["outcomes"]
            failures=[r["case"] for r in rows if not r["residual"] and r["eligible"]!=r["integrity"]["allows"]]
            assert failures,name
            outcomes[name]=sorted(failures)
    return outcomes

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
