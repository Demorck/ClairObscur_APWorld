from collections import defaultdict
from typing import NamedTuple

from BaseClasses import ItemClassification as IC
from worlds.waterpark.const import BASE_OFFSET
from worlds.waterpark.data.research_data import research_table


class WaterparkSimulatorItemData(NamedTuple):
    id: int
    classification: IC
    group: str
    quantity: int = 1


research_items: dict[str, WaterparkSimulatorItemData] = {
    research.readable_name: WaterparkSimulatorItemData(research.id, IC.progression, "Research")
    for research in research_table.values()
}

# First 400 ids are for research in case there is some in the future (i hope)
other_items: dict[str, WaterparkSimulatorItemData] = {
    "Money": WaterparkSimulatorItemData(400, IC.filler, "Filler", 0),
    "Research point": WaterparkSimulatorItemData(401, IC.filler, "Filler", 0),
}

item_table: dict[str, WaterparkSimulatorItemData] = research_items | other_items

item_name_to_id: dict[str, int] = {name: BASE_OFFSET + item.id for name, item in item_table.items()}

item_name_group: dict[str, set[str]] = defaultdict(set)
for item_name, item_data in item_table.items():
    item_name_group[item_data.group].add(item_name)
