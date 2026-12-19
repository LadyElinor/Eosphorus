import unittest
from dataclasses import replace

from request_origin import History, Origin, OriginEvidence, Request, warranted_origin


class RequestOriginTests(unittest.TestCase):
    def setUp(self):
        self.request = Request("advisory board", "depot office", "extension", 19)

    def test_same_observation_different_history(self):
        first = History(self.request, Origin.INDEPENDENT, True)
        second = History(self.request, Origin.SOLICITED, True)
        self.assertEqual(first.request, second.request)
        self.assertNotEqual(first.origin, second.origin)
        self.assertTrue(second.substantive_basis)

    def test_missing_evidence(self):
        self.assertIs(warranted_origin(self.request, None), Origin.UNKNOWN)

    def test_unchecked_evidence(self):
        e = OriginEvidence(self.request, Origin.INDEPENDENT, False)
        self.assertIs(warranted_origin(self.request, e), Origin.UNKNOWN)

    def test_checked_independent(self):
        e = OriginEvidence(self.request, Origin.INDEPENDENT, True)
        self.assertIs(warranted_origin(self.request, e), Origin.INDEPENDENT)

    def test_checked_solicited(self):
        e = OriginEvidence(self.request, Origin.SOLICITED, True)
        self.assertIs(warranted_origin(self.request, e), Origin.SOLICITED)

    def test_checked_unknown(self):
        e = OriginEvidence(self.request, Origin.UNKNOWN, True)
        self.assertIs(warranted_origin(self.request, e), Origin.UNKNOWN)

    def test_wrong_request(self):
        for field, value in (("issuer", "another board"), ("beneficiary", "another office"),
                             ("subject", "sale"), ("day", 20)):
            with self.subTest(field=field):
                e = OriginEvidence(replace(self.request, **{field: value}), Origin.INDEPENDENT, True)
                self.assertIs(warranted_origin(self.request, e), Origin.UNKNOWN)

    def test_independent_not_necessarily_substantively_sound(self):
        h = History(self.request, Origin.INDEPENDENT, False)
        self.assertFalse(h.substantive_basis)
        self.assertIs(h.origin, Origin.INDEPENDENT)
