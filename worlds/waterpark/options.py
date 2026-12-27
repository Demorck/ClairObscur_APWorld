from dataclasses import dataclass

from Options import Range, PerGameCommonOptions, StartInventory, Toggle, OptionGroup, Choice


class GoalStars(Range):
    """
    Number of stars your park needs to finish the game.
    Research that needs this many stars or more is not randomized
    The sixth is not a goal for now
    """
    display_name = "Goal stars"
    range_start = 2
    range_end = 5
    default = 5


class MissionType(Choice):
    """
    What kind of mission are locations
    Primary: Only missions that gives stars are location
    Mission: Every mission gives location (except for Museum one that a number of missions) + primary
    Condition: Every little check in every mission gives location (that's a lot) + mission + primary
    """
    display_name = "Mission type"
    option_primary = 0
    option_stage = 1
    option_condition = 2
    default = 1


class MuseumMission(Range):
    """
    How much mission from museum gives location. The type of museum (fantasy, aztec, etc. is whatever you want)
    Does nothing if MissionType is set to primary
    """
    display_name = "Museum mission count"
    range_start = 0
    range_end = 100
    default = 10


########################
####### ACTION #########
########################

class ToggleActionLocations(Toggle):
    """
    Enable action locations. Those locations are defined below (it adds a lot of cool checks)
    """
    display_name = "Toggle Action Locations"
    default = 1


class CleanTrashNumberLocations(Range):
    """
    Putting X trash in a trash bag could be a location (X is an option defined below). This option defines how many locations of this action you have
    """
    display_name = "Clean trash location count"
    range_start = 1
    range_end = 10
    default = 5


class CleanTrashAmountForEach(Range):
    """
    How many X trash you need to put in trash bag to send one location.
    """
    display_name = "Clean trash amount for each location"
    range_start = 1
    range_end = 50
    default = 10


class BuildNumberLocations(Range):
    """
    Build X buildings could be a location (X is an option defined below). This option defines how many locations of this action you have
    """
    display_name = "Build location count"
    range_start = 1
    range_end = 10
    default = 5


class BuildAmountForEach(Range):
    """
    How many building you need to build to send one location.
    """
    display_name = "Build amount for each location"
    range_start = 1
    range_end = 50
    default = 10


class VisitorSlideNumberLocations(Range):
    """
    When X visitor slide, it could be a location (X is an option defined below). This option defines how many locations of this action you have
    """
    display_name = "Visitor slide location count"
    range_start = 1
    range_end = 10
    default = 5


class VisitorSlideAmountForEach(Range):
    """
    How many visitors needs to slide to send one location.
    """
    display_name = "Visitor slide amount for each location"
    range_start = 1
    range_end = 50
    default = 10


class SellTicketNumberLocations(Range):
    """
    When you sell X ticket, it could be a location (X is an option defined below). This option defines how many locations of this action you have
    """
    display_name = "Selling ticket location count"
    range_start = 1
    range_end = 10
    default = 5


class SellTicketAmountForEach(Range):
    """
    How many you need to sell a ticket for one location.
    """
    display_name = "Selling ticket amount for each location"
    range_start = 1
    range_end = 50
    default = 10


class PromoteParkNumberLocations(Range):
    """
    When you promote X times (with flyer), it could be a location (X is an option defined below). This option defines how many locations of this action you have
    """
    display_name = "Promote park location count"
    range_start = 1
    range_end = 10
    default = 5


class PromoteParkAmountForEach(Range):
    """
    How many X times you need to promote your park to send one location.
    """
    display_name = "Promote park amount for each location"
    range_start = 1
    range_end = 50
    default = 10


class WaterparkStartInventory(StartInventory):
    """
    Start with these items
    """


@dataclass
class WaterparkSimulatorOptions(PerGameCommonOptions):
    goal_stars: GoalStars

    mission_type: MissionType
    museum_mission: MuseumMission

    toggle_action_locations: ToggleActionLocations
    clean_trash_number: CleanTrashNumberLocations
    clean_trash_amount: CleanTrashAmountForEach
    build_number: BuildNumberLocations
    build_amount: BuildAmountForEach
    visitor_slide_number: VisitorSlideNumberLocations
    visitor_slide_amount: VisitorSlideAmountForEach
    sell_ticket_number: SellTicketNumberLocations
    sell_ticket_amount: SellTicketAmountForEach
    promote_park_number: PromoteParkNumberLocations
    promote_park_amount: PromoteParkAmountForEach


OPTIONS_GROUP = [
    OptionGroup("Missions", [MissionType, MuseumMission]),
    OptionGroup(
        "Action locations", [
            ToggleActionLocations,
            CleanTrashNumberLocations,
            CleanTrashAmountForEach,
            BuildNumberLocations,
            BuildAmountForEach,
            VisitorSlideNumberLocations,
            VisitorSlideAmountForEach,
            SellTicketNumberLocations,
            SellTicketAmountForEach,
            PromoteParkNumberLocations,
            PromoteParkAmountForEach
        ]),
]
