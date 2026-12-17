import tempfile
import unittest
from pathlib import Path

from integration.check_review import blob_sha, load_checked


class ReviewReceipt(unittest.TestCase):
    def test_git_blob_hash_includes_header(self):
        self.assertEqual(blob_sha(b"test\n"), "9daeafb9864cf43055ae93beb0afd6c7d144bfa4")

    def test_changed_input_is_rejected_before_counting(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bench/regression.jsonl"
            path.parent.mkdir(parents=True)
            path.write_text("{}\n")
            with self.assertRaisesRegex(ValueError, "differs from the pinned Git object"):
                load_checked(Path(folder), "bench/regression.jsonl")
