"""
Checks on the tables only, no multiworld is built here so it's fast
"""
import unittest
from collections import Counter

from ..data.research_data import research_table
from ..items import item_name_to_id
from ..locations import location_name_to_id
from ..rules import STAR_REQUIREMENTS


class TestData(unittest.TestCase):
    def test_ids_are_unique(self) -> None:
        for table in (item_name_to_id, location_name_to_id):
            shared = [ap_id for ap_id, count in Counter(table.values()).items() if count > 1]
            self.assertEqual([], shared)

    def test_parents_exist_and_are_not_in_a_higher_tier(self) -> None:
        for key, research in research_table.items():
            for parent in research.requires or ():
                with self.subTest(research=key, parent=parent):
                    self.assertIn(parent, research_table)
                    self.assertLessEqual(research_table[parent].tier, research.tier)

    def test_star_researches_are_in_a_lower_tier(self) -> None:
        for stars, keys in STAR_REQUIREMENTS.items():
            for key in keys:
                with self.subTest(stars=stars, research=key):
                    self.assertLess(research_table[key].tier, stars)
