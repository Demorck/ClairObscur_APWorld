from collections import defaultdict
from typing import NamedTuple

from worlds.waterpark.const import BASE_OFFSET, LOCATION_OFFSET, ACTIONS
from worlds.waterpark.data.mission_data import MissionData, ConditionData, mission_table
from worlds.waterpark.data.research_data import ResearchData, research_table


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


# Same as items.
# Ends at 243 but in case of future updates, ends at 400
research_location: dict[str, WaterparkSimulatorLocationData] = {
    research_location_name(research): WaterparkSimulatorLocationData(research.id, f"Tier {research.tier}", "Research")
    for research in research_table.values()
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
    current_id = 601
    result: dict[str, WaterparkSimulatorLocationData] = {}
    for mission in mission_table.values():
        for index, stage in enumerate(mission.stages, start=1):
            for condition in stage:
                if not condition.is_check:
                    continue

                name = mission_location_name(mission, condition)
                if name in result:
                    raise ValueError(f"Mission {name} already exists")

                result[name] = WaterparkSimulatorLocationData(current_id, f"Tier {mission.tier}", "Missions")
                current_id += 1

            name = mission_stage_location_name(mission, index)
            result[name] = WaterparkSimulatorLocationData(current_id, f"Tier {mission.tier}", "Missions")
            current_id += 1

        result[mission.readable_name] = WaterparkSimulatorLocationData(current_id, f"Tier {mission.tier}", "Missions")
        current_id += 1

    return result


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
