from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld
from worlds.waterpark.options import OPTIONS_GROUP


class WaterparkSimulatorWebWorld(WebWorld):
    theme = "stone"

    setup = Tutorial(
        "Multiworld Setup Guide",
        "Setup guide for Waterpark Simulator",
        "English",
        "setup_en.md",
        "setup/en",
        ["Démorck"]
    )

    tutorials = [setup]
    option_groups = OPTIONS_GROUP
