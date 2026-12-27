"""
Checks on the tables only, no multiworld is built here so it's fast
"""
import unittest
from collections import Counter

from ..data.mission_data import mission_table
from ..data.research_data import research_table
from ..items import item_name_to_id
from ..locations import location_name_to_id
from ..rules import star_groups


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

    def test_mission_techs_exists(self) -> None:
        for key, mission in mission_table.items():
            for stage in mission.stages:
                techs = [
                    tech
                    for condition in stage
                    for group in condition.techs
                    for tech in group
                ]

                for tech in techs:
                    with self.subTest(mission=key, tech=tech):
                        self.assertTrue(tech in research_table)

    def test_star_researches_are_in_a_lower_tier(self) -> None:
        for stars in range(1, 6):
            for group in star_groups(stars):
                with self.subTest(stars=stars, group=group[0]):
                    self.assertLess(research_table[group[0]].tier, stars)
