from collections import defaultdict
from typing import NamedTuple

from worlds.waterpark.const import BASE_OFFSET, LOCATION_OFFSET, ACTIONS
from worlds.waterpark.data.mission_data import MissionData, ConditionData, star_missions
from worlds.waterpark.data.research_data import ResearchData, research_table
from worlds.waterpark.options import MissionType, MuseumMission


class WaterparkSimulatorLocationData(NamedTuple):
    id: int
    region: str
    location_group: str


def research_location_name(research: ResearchData) -> str:
    return f"Research - {research.readable_name}"


def action_location_name(action: str, index: int) -> str:
    return f"Action - {action}: {index}"


def mission_location_name(mission: MissionData, condition: ConditionData) -> str:
    return f"Mission - {mission.readable_name}: {condition.name}"


def mission_stage_location_name(mission: MissionData, stage_number: int) -> str:
    return f"Mission - {mission.readable_name}: Finish stage {stage_number}"


def mission_end_location_name(mission: MissionData) -> str:
    return f"Mission - {mission.readable_name}"


def museum_location_name(index: int) -> str:
    return f"Museum - Mission {index}"


def mission_checks(mission: MissionData, mission_type: int) -> dict[str, tuple[tuple[str, ...], ...]]:
    checks: dict[str, tuple[tuple[str, ...], ...]] = {}
    groups: tuple[tuple[str, ...], ...] = ()

    for i, stage in enumerate(mission.stages, start=1):
        groups += tuple(group for condition in stage for group in condition.techs)
        conditions = [condition for condition in stage if condition.is_check]

        if mission_type >= MissionType.option_condition:
            for conditions in conditions:
                checks[mission_location_name(mission, conditions)] = groups

        if mission_type >= MissionType.option_stage and conditions:
            checks[mission_stage_location_name(mission, i)] = groups

    checks[mission_end_location_name(mission)] = groups

    return checks


# Same as items.
# Ends at 243 but in case of future updates, ends at 400
research_location: dict[str, WaterparkSimulatorLocationData] = {
    research_location_name(research): WaterparkSimulatorLocationData(research.id, f"Tier {research.tier}", "Research")
    for research in research_table.values() if research.in_tree
}


# 10 x number of actions locations
# We can have like 200 later ig
def action_location() -> dict[str, WaterparkSimulatorLocationData]:
    current_id = 401
    result: dict[str, WaterparkSimulatorLocationData] = {}
    for action in ACTIONS:
        for i in range(1, 11):
            name = action_location_name(action, i)
            result[name] = WaterparkSimulatorLocationData(current_id, "Actions", "Actions")
            current_id += 1

    return result


# 401 + 200 = 601 wow
def mission_location() -> dict[str, WaterparkSimulatorLocationData]:
    names = [museum_location_name(i) for i in range(1, MuseumMission.range_end + 1)]
    for mission in star_missions.values():
        names += mission_checks(mission, MissionType.option_condition)

    if len(names) != len(set(names)):
        raise ValueError("Two missions have the same name")

    return {
        name: WaterparkSimulatorLocationData(current_id, "Missions", "Missions")
        for current_id, name in enumerate(names, start=601)
    }


other_locations: dict[str, WaterparkSimulatorLocationData] = {}

location_table: dict[str, WaterparkSimulatorLocationData] = (
        research_location | action_location() | other_locations | mission_location()
)

location_name_to_id: dict[str, int] = {
    name: BASE_OFFSET + LOCATION_OFFSET + location.id for name, location in location_table.items()
}

location_name_groups: dict[str, set[str]] = defaultdict(set)
for location_name, location_data in location_table.items():
    location_name_groups[location_data.location_group].add(location_name)
