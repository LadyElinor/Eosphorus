import unittest

from artifact_binding import (
    ArtifactReceipt,
    artifact_identity_bound,
    digest_bound,
    format_bound,
    presence_check_passed,
    revision_bound,
)


def receipt(**changes):
    values = {
        "present": True,
        "size_bytes": 148_996,
        "declared_digest": "sha256:new",
        "observed_digest": "sha256:new",
        "declared_format": "AP242",
        "observed_format": "AP242",
        "declared_revision": "rev:new",
        "observed_revision": "rev:new",
    }
    values.update(changes)
    return ArtifactReceipt(**values)


class ArtifactBindingTests(unittest.TestCase):
    def test_presence_does_not_bind_stale_payload(self):
        stale = receipt(
            declared_digest="sha256:old",
            declared_revision="rev:old",
        )
        self.assertTrue(presence_check_passed(stale))
        self.assertFalse(digest_bound(stale))
        self.assertFalse(revision_bound(stale))
        self.assertFalse(artifact_identity_bound(stale))

    def test_matching_digest_does_not_bind_wrong_format(self):
        mislabeled = receipt(observed_format="AP214")
        self.assertTrue(digest_bound(mislabeled))
        self.assertFalse(format_bound(mislabeled))
        self.assertFalse(artifact_identity_bound(mislabeled))

    def test_blank_equal_fields_do_not_count_as_bindings(self):
        blank = receipt(
            declared_digest="",
            observed_digest="",
            declared_format="",
            observed_format="",
            declared_revision="",
            observed_revision="",
        )
        self.assertTrue(presence_check_passed(blank))
        self.assertFalse(digest_bound(blank))
        self.assertFalse(format_bound(blank))
        self.assertFalse(revision_bound(blank))
        self.assertFalse(artifact_identity_bound(blank))

    def test_full_supplied_binding_can_pass(self):
        self.assertTrue(artifact_identity_bound(receipt()))

    def test_empty_or_absent_artifact_fails_presence(self):
        self.assertFalse(presence_check_passed(receipt(size_bytes=0)))
        self.assertFalse(presence_check_passed(receipt(present=False)))

    def test_negative_size_is_rejected(self):
        with self.assertRaises(ValueError):
            receipt(size_bytes=-1)


if __name__ == "__main__":
    unittest.main()
