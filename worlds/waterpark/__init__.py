from typing import Any

from BaseClasses import Item
from Options import OptionError
from worlds.AutoWorld import World
from worlds.waterpark import items, locations, regions, rules
from worlds.waterpark.const import GAME_NAME
from worlds.waterpark.data.research_data import research_table
from worlds.waterpark.options import WaterparkSimulatorOptions
from worlds.waterpark.web import WaterparkSimulatorWebWorld


class WaterparkSimulatorItem(Item):
    game = GAME_NAME


class WaterparkSimulatorWorld(World):
    game = GAME_NAME
    web = WaterparkSimulatorWebWorld()

    options_dataclass = WaterparkSimulatorOptions
    options: WaterparkSimulatorOptions

    item_name_to_id = items.item_name_to_id
    item_name_groups = items.item_name_group

    location_name_to_id = locations.location_name_to_id
    location_name_groups = locations.location_name_groups

    filler = []

    def generate_early(self) -> None:
        self.filler = [name for (name, item) in items.item_table.items() if item.group == "Filler"]

    def create_item(self, name: str) -> WaterparkSimulatorItem:
        return WaterparkSimulatorItem(name, items.item_table[name].classification, self.item_name_to_id[name],
                                      self.player)

    def create_regions(self) -> None:
        regions.create_regions(self)

    def create_items(self) -> None:
        self.item_pool = []

        for research in research_table.values():
            if research.tier < self.options.goal_stars.value:
                self.item_pool.append(self.create_item(research.readable_name))

        for name, item in items.other_items.items():
            self.item_pool += [self.create_item(name) for _ in range(item.quantity)]

        # Add filler to match the amount of locations
        free_locations = len(self.multiworld.get_unfilled_locations(self.player))
        remaining_items_to_generate = free_locations - len(self.item_pool)

        if remaining_items_to_generate < 0:
            raise OptionError(f"Waterpark Simulator: the item pool holds {len(self.item_pool)} items but only "
                              f"{free_locations} locations are open. Include more locations or pick a further goal"
                              )

        for i in range(0, remaining_items_to_generate):
            item_name = self.filler[i % len(self.filler)]
            self.item_pool.append(self.create_item(item_name))

        self.multiworld.itempool += self.item_pool

    def fill_slot_data(self) -> dict[str, Any]:
        slot_data: dict[str, Any] = {
            "options": self.options.as_dict(
                "goal_stars",

                # Missions
                "mission_type", "museum_mission",

                # Actions
                "toggle_action_locations", "clean_trash_number", "clean_trash_amount", "build_number",
                "build_amount", "visitor_slide_number", "visitor_slide_amount", "sell_ticket_number",
                "sell_ticket_amount", "promote_park_number", "promote_park_amount"
            )
        }

        return slot_data

    def set_rules(self) -> None:
        rules.set_rules(self)

    def get_filler_item_name(self) -> str:
        return self.random.choice(self.filler)
