from typing import TYPE_CHECKING

from rule_builder.rules import HasAll, Has, And, HasAny
from worlds.waterpark.data.research_data import research_table
from worlds.waterpark.locations import research_location_name

if TYPE_CHECKING:
    from worlds.waterpark import WaterparkSimulatorWorld

STAR_REQUIREMENTS: dict[int, tuple[str, ...]] = {
    1: ("Trash_Can_0", "Showers_0"),
    2: ("Park_Size_1", "Watergun_1", "Tips_1", "Trash_Bag_1", "Drink_Stall_1", "Lounges_1", "Pools_1", "Slides_1",
        "Decorations_Park_1"),
    3: ("Paint_Brush_2", "Food_Vending_Machine_1", "Ticket_Machines_1", "Trash_Can_2", "Showers_1", "Park_Size_2",
        "Lounges_2", "Pools_2", "Decorations_Park_2"),
    4: ("Poster_Marketing", "Drink_Vending_1", "Tazer_1", "Lounges_3", "Slides_3", "Pools_3", "Decorations_Park_3"),
    5: ("Run_1", "Food_Stall_2", "Trash_Bag_3", "Pools_4", "Slides_4", "Decorations_Park_4"),
}


def has_researches(keys: tuple[str, ...]) -> HasAll:
    return HasAll(*(research_table[key].readable_name for key in keys))

def has_groups(groups: tuple[tuple[str, ...], ...]) -> And:
    return And(*(HasAny(*(research_table[key].readable_name for key in group)) for group in groups))


def set_rules(world: "WaterparkSimulatorWorld") -> None:
    goal = world.options.goal_stars.value

    # Stars requirements
    for stars in range(1, goal):
        world.set_rule(world.get_entrance(f"Reach {stars} stars"), has_researches(STAR_REQUIREMENTS[stars]))

    # Goal
    world.set_rule(world.get_location("Goal reached"), has_researches(STAR_REQUIREMENTS[goal]))
    world.set_completion_rule(Has("Victory"))
