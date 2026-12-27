from typing import TYPE_CHECKING

from BaseClasses import Location, Region
from Options import Range
from worlds.waterpark.const import GAME_NAME, MUSEUM_TIER
from worlds.waterpark.data.mission_data import star_missions
from worlds.waterpark.locations import location_table, action_location_name, name, mission_checks, museum_location_name
from worlds.waterpark.options import MissionType

if TYPE_CHECKING:
    from worlds.waterpark import WaterparkSimulatorWorld

class WaterparkSimulatorLocation(Location):
    game = GAME_NAME

def add_actions_locations(world: "WaterparkSimulatorWorld") -> None:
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

def add_missions_locations(world: "WaterparkSimulatorWorld") -> None:
    goal = world.options.goal_stars.value
    mission_type = world.options.mission_type.value

    for key, mission in star_missions.items():
        if mission.tier >= goal or key == f"ParkRating{goal}": continue

        world.get_region(f"Tier {mission.tier}").add_locations({
            name: world.location_name_to_id[name] for name in mission_checks(mission, mission_type)
        }, WaterparkSimulatorLocation)

    # Since museum opens when 2 stars, everything from museum needs to have goal above 2 stars
    if mission_type == MissionType.option_primary or goal <= MUSEUM_TIER:
        return

    count = world.options.museum_mission.value
    for i in range(1, count + 1):
        tier = MUSEUM_TIER + (i - 1) * (goal - MUSEUM_TIER) // count # linear distribution of mission in [MUSEUM_TIER; GOAL]
        name = museum_location_name(i)
        world.get_region(f"Tier {tier}").add_locations({
            name: world.location_name_to_id[name]
        }, WaterparkSimulatorLocation)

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

    add_missions_locations(world)

    previous.add_event("Goal reached", "Victory", location_type=WaterparkSimulatorLocation)
