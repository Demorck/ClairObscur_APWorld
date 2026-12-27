from typing import TYPE_CHECKING

from rule_builder.rules import HasAll, Has, And, HasAny
from worlds.waterpark.data.mission_data import star_missions
from worlds.waterpark.data.research_data import research_table
from worlds.waterpark.locations import research_location_name, mission_checks, mission_end_location_name, \
    museum_location_name

if TYPE_CHECKING:
    from worlds.waterpark import WaterparkSimulatorWorld

def has_groups(groups: tuple[tuple[str, ...], ...]) -> And:
    """
    My logic courses is useful, that's conjunctive normal form
    """
    unique_groups = dict.fromkeys(groups)
    any_rules = []

    for group in unique_groups:
        readable_names = []
        for key in group:
            name = research_table[key].readable_name
            readable_names.append(name)

        any_rules.append(HasAny(*readable_names))

    return And(*any_rules)

def star_groups(stars: int) -> tuple[tuple[str, ...], ...]:
    return tuple(
        group
        for mission in star_missions.values() if mission.tier < stars
        for stage in mission.stages
        for condition in stage
        for group in condition.techs
    )

def set_mission_rules(world: "WaterparkSimulatorWorld") -> None:
    locations = {location.name: location for location in world.get_locations()}
    mission_type = world.options.mission_type.value

    previous: tuple[tuple[str, ...], ...] = ()

    for key, mission in star_missions.items():
        checks = mission_checks(mission, mission_type)
        for name, groups in checks.items():
            current = previous + groups
            if name in locations and len(current) != 0:
                world.set_rule(locations[name], has_groups(current))

        previous += checks[mission_end_location_name(mission)]

        # Museum here
        if key == "ParkRating2_5":
            for i in range(1, world.options.museum_mission.value + 1):
                name = museum_location_name(i)
                if name in locations:
                    world.set_rule(locations[name], has_groups(previous))


def set_rules(world: "WaterparkSimulatorWorld") -> None:
    goal = world.options.goal_stars.value

    # Stars requirements
    for stars in range(1, goal):
        world.set_rule(world.get_entrance(f"Reach {stars} stars"), has_groups(star_groups(stars)))

    set_mission_rules(world)

    # Goal
    world.set_rule(world.get_location("Goal reached"), has_groups(star_groups(goal)))
    world.set_completion_rule(Has("Victory"))
