import unittest

from contract_lineage import (
    ContractReceipt,
    current_accepts,
    historically_reviewable,
    same_payload,
)


class ContractLineageTests(unittest.TestCase):
    def setUp(self):
        self.legacy = ContractReceipt("v1", "archive-old", "payload-a", "v1", True)
        self.current = ContractReceipt("v2", "archive-new", "payload-a", "v2", True)

    def test_exact_current_contract_accepts(self):
        self.assertTrue(
            current_accepts(
                self.current,
                expected_version="v2",
                expected_archive_digest="archive-new",
            )
        )

    def test_legacy_receipt_does_not_pass_current_contract(self):
        self.assertFalse(
            current_accepts(
                self.legacy,
                expected_version="v2",
                expected_archive_digest="archive-new",
            )
        )

    def test_retained_legacy_receipt_can_remain_historically_reviewable(self):
        self.assertTrue(historically_reviewable(self.legacy, ["v1", "v2"]))

    def test_missing_legacy_decoder_blocks_historical_review(self):
        self.assertFalse(historically_reviewable(self.legacy, ["v2"]))

    def test_relabelling_old_verification_does_not_promote_it(self):
        relabelled = ContractReceipt("v2", "archive-new", "payload-a", "v1", True)
        self.assertFalse(
            current_accepts(
                relabelled,
                expected_version="v2",
                expected_archive_digest="archive-new",
            )
        )

    def test_same_payload_does_not_mean_same_archive(self):
        self.assertTrue(same_payload(self.legacy, self.current))
        self.assertNotEqual(self.legacy.archive_digest, self.current.archive_digest)

    def test_retention_is_required_for_historical_review(self):
        discarded = ContractReceipt("v1", "archive-old", "payload-a", "v1", False)
        self.assertFalse(historically_reviewable(discarded, ["v1"]))


if __name__ == "__main__":
    unittest.main()

