from typing import TYPE_CHECKING

from BaseClasses import Location, Region
from Options import Range
from worlds.waterpark.const import GAME_NAME
from worlds.waterpark.locations import location_table, action_location_name

if TYPE_CHECKING:
    from worlds.waterpark import WaterparkSimulatorWorld

class WaterparkSimulatorLocation(Location):
    game = GAME_NAME

def add_actions_locations(world: "WaterparkSimulatorWorld", region: Region) -> None:
    goal = world.options.goal_stars.value

    def intern(option: int, action_name: str):
        for i in range(1, option + 1):
            tier = (i - 1) * goal // option
            name = action_location_name(action_name, i)
            world.get_region(f"Tier {tier}").add_locations({
                name: world.location_name_to_id[name]
            }, WaterparkSimulatorLocation)

    intern(world.options.clean_trash_number.value, "Clean trash")
    intern(world.options.build_number.value, "Build building")
    intern(world.options.sell_ticket_number.value, "Sell ticket")
    intern(world.options.promote_park_number.value, "Promote Park")
    intern(world.options.visitor_slide_number.value, "Visitors Slide")


def create_regions(world: "WaterparkSimulatorWorld") -> None:
    previous = Region("Menu", world.player, world.multiworld)
    world.multiworld.regions.append(previous)

    for tier in range(0, world.options.goal_stars.value):
        region = Region(f"Tier {tier}", world.player, world.multiworld)
        region.add_locations({
            name: world.location_name_to_id[name]
            for name, location in location_table.items() if location.region == region.name
        }, WaterparkSimulatorLocation)

        world.multiworld.regions.append(region)

        previous.connect(region, f"Reach {tier} stars")
        previous = region

    if world.options.toggle_action_locations.value:
        add_actions_locations(world)

    previous.add_event("Goal reached", "Victory", location_type=WaterparkSimulatorLocation)
