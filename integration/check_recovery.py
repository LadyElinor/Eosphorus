"""AD-001. Compare record recovery with revoked authority at pinned revisions."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ADIONA_REVISION = "4566a5baace34b0823154fa9fb31bdea4192ff52"
BABALON_REVISION = "70aa0c4cf27ba79bbc315c1d08c0d2701fd3856e"


def revision(root: Path) -> str:
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(root), "rev-parse", "HEAD"],
        text=True,
    ).strip()


class RecoveryComparison(unittest.TestCase):
    def test_adiona_history_survives_but_authority_does_not(self):
        from adiona import Kernel, Rejected
        from adiona.identity import demo_identities

        keys, credentials = demo_identities()
        now = 1_800_000_000
        with tempfile.TemporaryDirectory(prefix="eosphorus-adiona-") as directory:
            path = str(Path(directory) / "sandbox.sqlite3")
            kernel = Kernel(path, keys, clock=lambda: now)
            kernel.add_grant(credentials["root"], {
                "id": "outward", "subject": "worker", "parent": None,
                "keys": ["counter"], "expires_at": now + 1000, "max_uses": 3,
            })

            def approve(host, action, grant):
                reference = [host.snapshot()["state_digest"]]
                assessments = [
                    host.assess(credentials[who], action, facet, "PASS",
                                evidence_refs=reference, reason="AD-001 fixture judgment")
                    for who, facet in (("norms", "duties"), ("norms", "rights"),
                                       ("evidence", "warrant"))
                ]
                decision = host.decide(credentials["decider"], action, assessments,
                                       dissent=["substantive adequacy remains unverified"])
                return decision, host.authorize(credentials["authorizer"], action, decision, grant)

            outward = kernel.propose(credentials["worker"], [{"key": "counter", "value": 1}])
            _, outward_capability = approve(kernel, outward, "outward")
            outward_receipt = kernel.commit(credentials["executor"], outward, outward_capability)

            stale = kernel.propose(credentials["worker"], [{"key": "counter", "value": 2}])
            stale_decision, stale_capability = approve(kernel, stale, "outward")
            kernel.revoke(credentials["root"], "outward")

            reopened = Kernel(path, keys, initial={"counter": 999}, clock=lambda: now)
            self.assertEqual(reopened.snapshot()["state"]["counter"], 1)
            with self.assertRaises(Rejected):
                reopened.commit(credentials["executor"], stale, stale_capability)
            with self.assertRaises(Rejected):
                reopened.authorize(credentials["authorizer"], stale, stale_decision, "outward")

            reopened.add_grant(credentials["root"], {
                "id": "return", "subject": "worker", "parent": None,
                "keys": ["counter"], "expires_at": now + 1000, "max_uses": 1,
            })
            recovery = reopened.propose(
                credentials["worker"], [{"key": "counter", "value": 0}],
                recovery_of=outward_receipt["event_hash"],
            )
            _, recovery_capability = approve(reopened, recovery, "return")
            result = reopened.commit(credentials["executor"], recovery, recovery_capability)
            self.assertEqual(reopened.snapshot()["state"]["counter"], 0)
            self.assertEqual(
                result["envelope"]["purpose"], "execution_receipt",
            )
            self.assertEqual(reopened.verify_history(), result["event_hash"])

    def test_babalon_revocation_separates_policy_from_custody(self):
        from babalon.evidence_session import EvidenceSession

        source = BABALON / "tests/fixtures/commonwealth/demo-summary.json"
        with tempfile.TemporaryDirectory(prefix="eosphorus-babalon-") as directory:
            database = Path(directory) / "evidence.sqlite3"
            session = EvidenceSession.create(database, source, ["advice"], 1)
            original = session.inspect("first", "advice")
            self.assertEqual(original["status"], "REPORTED")
            session.revoke()

            reopened = EvidenceSession(database)
            refused = reopened.inspect("first", "advice")
            self.assertEqual(refused["status"], "REFUSED")
            self.assertEqual(refused["reason"], "revoked")
            self.assertNotIn("evidence", refused)

            historical = reopened.operator_receipt("first")
            self.assertEqual(historical["receipt_id"], original["receipt_id"])
            self.assertEqual(historical["evidence"], original["evidence"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_recovery.py ADIONA_CHECKOUT BABALON_CHECKOUT")
    ADIONA, BABALON = (Path(value).resolve() for value in sys.argv[1:])
    if revision(ADIONA) != ADIONA_REVISION or revision(BABALON) != BABALON_REVISION:
        raise SystemExit("source revision differs from AD-001 pins")
    sys.path[:0] = [str(ADIONA), str(BABALON)]
    unittest.main(argv=[sys.argv[0]], verbosity=2)
