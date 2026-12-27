from collections import defaultdict
from typing import NamedTuple

from worlds.waterpark.const import BASE_OFFSET, LOCATION_OFFSET, ACTIONS
from worlds.waterpark.data.research_data import ResearchData, research_table


class WaterparkSimulatorLocationData(NamedTuple):
    id: int
    region: str
    location_group: str


def research_location_name(research: ResearchData) -> str:
    return f"Research - {research.readable_name}"

def action_location_name(action: str, index: int) -> str:
    return f"Action - {action}: {index}"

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



other_locations: dict[str, WaterparkSimulatorLocationData] = {}

location_table: dict[str, WaterparkSimulatorLocationData] = research_location | action_location() | other_locations

location_name_to_id: dict[str, int] = {
    name: BASE_OFFSET + LOCATION_OFFSET + location.id for name, location in location_table.items()
}

location_name_groups: dict[str, set[str]] = defaultdict(set)
for location_name, location_data in location_table.items():
    location_name_groups[location_data.location_group].add(location_name)
