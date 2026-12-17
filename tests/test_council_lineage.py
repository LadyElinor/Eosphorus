from unittest import TestCase

from council_lineage import Receipt, comparison, family_component_count, primary_count


class CouncilLineage(TestCase):
    def test_primary_family_can_split_a_recorded_shared_family(self):
        self.assertEqual(
            comparison(),
            {"primary_family_count": 2, "all_family_component_count": 1},
        )

    def test_unclassified_means_unknown_not_independent(self):
        receipts = (Receipt("institutional"), Receipt("care"))
        self.assertEqual(primary_count(receipts), 2)
        self.assertEqual(family_component_count(receipts), 2)
        self.assertTrue(all(not receipt.all_families for receipt in receipts))

    def test_overlap_is_transitive_for_a_lineage_component(self):
        receipts = (
            Receipt("a", "one", ("one", "two")),
            Receipt("b", "two", ("two", "three")),
            Receipt("c", "three", ("three",)),
        )
        self.assertEqual(primary_count(receipts), 3)
        self.assertEqual(family_component_count(receipts), 1)
