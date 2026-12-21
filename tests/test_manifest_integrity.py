import hashlib
import unittest

from manifest_integrity import verify_manifest


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


class ManifestIntegrityTests(unittest.TestCase):
    def test_matching_and_empty(self):
        payloads = {"a": b"old", "b": b""}
        r = verify_manifest(payloads, [(k, digest(v)) for k, v in payloads.items()], payloads)
        self.assertTrue(r.complete)
        self.assertEqual(r.matched, frozenset(payloads))

    def test_same_size_substitution(self):
        original, replacement = b"abc", b"xyz"
        self.assertEqual(len(original), len(replacement))
        self.assertEqual(len(digest(original)), 64)
        r = verify_manifest(["a"], [("a", digest(original))], {"a": replacement})
        self.assertFalse(r.complete)
        self.assertEqual(r.mismatch, {"a"})

    def test_missing_and_invalid(self):
        r = verify_manifest(["a", "b", "c", "d", "e"],
                            [("b", None), ("c", "z"*64), ("d", digest(b"")),
                             ("e", digest(b""))],
                            {"a": b"", "b": b"", "c": b"", "e": b""})
        self.assertEqual(r.missing_declaration, {"a", "b"})
        self.assertEqual(r.invalid_digest, {"c"})
        self.assertEqual(r.missing_payload, {"d"})
        self.assertEqual(r.matched, {"e"})
        self.assertFalse(r.complete)

    def test_duplicate_declarations_not_last_write_wins(self):
        for v in (digest(b"a"), digest(b"b")):
            r = verify_manifest(["a"], [("a", digest(b"a")), ("a", v)], {"a": b"a"})
            self.assertEqual(r.duplicate_declaration, {"a"})
            self.assertFalse(r.complete)

    def test_extra_keys_reported_not_credited(self):
        r = verify_manifest(["a"], [("a", digest(b"a")), ("b", digest(b"b"))],
                            {"a": b"a", "c": b"c"})
        self.assertTrue(r.complete)
        self.assertEqual(r.extra_declaration, {"b"})
        self.assertEqual(r.extra_payload, {"c"})
        self.assertEqual(r.matched, {"a"})

    def test_omitted_required_row(self):
        self.assertTrue(verify_manifest([], [], {}).complete)
        self.assertFalse(verify_manifest(["a"], [], {}).complete)

    def test_reject_invalid_roster_and_nonbytes(self):
        for keys in (["a", "a"], [""]):
            with self.assertRaises(ValueError):
                verify_manifest(keys, [], {})
        with self.assertRaises(ValueError):
            verify_manifest(["a"], [("", None)], {})
        with self.assertRaises(TypeError):
            verify_manifest(["a"], [], {"a": "not bytes"})

    def test_every_row_has_one_disposition(self):
        from itertools import product
        for states in product(range(6), repeat=3):
            roster = ["a", "b", "c"]
            rows, payloads = [], {}
            for key, state in zip(roster, states):
                if state == 0:
                    rows.append((key, digest(b"x")))
                    payloads[key] = b"x"
                elif state == 2:
                    rows.extend([(key, digest(b"x"))]*2)
                elif state == 3:
                    rows.append((key, "0"))
                elif state == 4:
                    rows.append((key, digest(b"x")))
                elif state == 5:
                    rows.append((key, digest(b"x")))
                    payloads[key] = b"y"
            r = verify_manifest(roster, rows, payloads)
            buckets = [r.matched, r.missing_declaration, r.duplicate_declaration,
                       r.invalid_digest, r.missing_payload, r.mismatch]
            self.assertEqual(set.union(*(set(x) for x in buckets)), set(roster))
            self.assertEqual(sum(map(len, buckets)), len(roster))
            self.assertEqual(r.complete, states == (0, 0, 0))
