from . import WaterparkTestBase
from ..data.research_data import research_table
from ..locations import action_location_name
from ..rules import STAR_REQUIREMENTS


class TestFiveStars(WaterparkTestBase):
    options = {"goal_stars": 5, "clean_trash_number": 10}

    def test_each_star_research_blocks_the_next_tier(self) -> None:
        for stars, keys in STAR_REQUIREMENTS.items():
            for key in keys:
                name = research_table[key].readable_name
                with self.subTest(stars=stars, missing=name):
                    state = self.multiworld.get_all_state()
                    state.remove(self.get_item_by_name(name))
                    if stars == 5:
                        self.assertFalse(state.can_reach_location("Goal reached", self.player))
                    else:
                        self.assertFalse(state.can_reach_region(f"Tier {stars}", self.player))

    def test_actions_are_spread_over_the_tiers(self) -> None:
        tiers = [self.world.get_location(action_location_name("Clean trash", i)).parent_region.name
                 for i in range(1, 11)]
        self.assertEqual([f"Tier {tier}" for tier in (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)], tiers)

    def test_last_actions_are_not_open_at_start(self) -> None:
        self.assertTrue(self.can_reach_location(action_location_name("Clean trash", 1)))
        self.assertFalse(self.can_reach_location(action_location_name("Clean trash", 10)))


class TestTwoStars(WaterparkTestBase):
    options = {"goal_stars": 2}

    def test_no_research_above_the_goal(self) -> None:
        in_pool = {item.name for item in self.multiworld.itempool}
        too_high = {research.readable_name for research in research_table.values() if research.tier >= 2}
        self.assertEqual(set(), in_pool & too_high)


class TestWithoutActions(WaterparkTestBase):
    options = {"toggle_action_locations": False}

    def test_no_action_location(self) -> None:
        actions = [location.name for location in self.multiworld.get_locations(self.player)
                   if location.name.startswith("Action")]
        self.assertEqual([], actions)


class TestOneAction(WaterparkTestBase):
    options = {"goal_stars": 5, "clean_trash_number": 1}

    def test_the_only_step_is_open_at_start(self) -> None:
        self.assertTrue(self.can_reach_location(action_location_name("Clean trash", 1)))
