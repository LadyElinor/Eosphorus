"""Disposable local mutation checks. Never modifies the repository source."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, shutil, json
cwd=Path(__file__).resolve().parent
source=(cwd/'frontier_mediator.py').read_text()
changes={
 "skip adverse flags": ('_require(body["positive"] is True, "adverse or unknown observation")','pass # deliberate mutation'),
 "skip live holds": ('_require(not active, "open safety notice or stay")','pass # deliberate mutation'),
 "skip artifact and payload binding": ('_require(sha256(artifact).hexdigest() == self.policy.target.artifact and\n                     sha256(payload).hexdigest() == request["payload_digest"],\n                     "actual artifact or payload digest mismatch")','pass # deliberate mutation'),
 "skip current checkpoint": ('body["policy"] == self.policy.fingerprint and body["head"] == head','body["policy"] == self.policy.fingerprint'),
 "skip closure quorum": ('_require(signed == required, "missing independent closure approval")','pass # deliberate mutation'),
 "skip observer quorum": ('_require(signed == required, "missing independent observation")','pass # deliberate mutation'),
 "skip witness head": ('_require((head["seq"], head["hash"]) == anchor[:2], "witness rollback or fork mismatch")','pass # deliberate mutation'),
}
for name,(original,replacement) in changes.items():
 assert source.count(original)==1,name
 with TemporaryDirectory() as tmp:
  p=Path(tmp)
  for fn in ('frontier_warrant.py','frontier_adversarial.py'):
   shutil.copyfile(cwd/fn,p/fn)
  (p/'frontier_mediator.py').write_text(source.replace(original,replacement))
  run=subprocess.run(['python','frontier_adversarial.py'],cwd=p,capture_output=True,text=True)
  if run.returncode:
   assert name == 'skip closure quorum' and 'AssertionError: unilateral closure succeeded' in run.stderr, run.stderr
   print(name, ': unilateral closure assertion detected'); continue
  rows=json.loads(run.stdout)['outcomes']
  bad=[r['case'] for r in rows if not r['out_of_model'] and r['should_allow']!=r['mediator_allows']]
  print(name,':',', '.join(bad))
  assert bad,name
