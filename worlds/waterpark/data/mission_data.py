from typing import NamedTuple

from worlds.waterpark.data.unlock_research import having_showers_lvl0, having_trash_bin_lvl0, having_lounge_lvl1, \
    having_pool_lvl1, having_slide_lvl1, having_trash_bin_lvl2, having_showers_lvl1, having_pool_lvl2, \
    having_lounge_lvl2, having_slide_lvl3, having_diving_board_lvl3, having_pool_lvl4, having_slide_lvl4, \
    having_slide_wonder, having_fountains, having_lounge_lvl3, having_greenery, having_light, having_umbrella_lvl3, \
    having_stone


class ConditionData(NamedTuple):
    name: str
    techs: tuple[tuple[str, ...], ...] = ()
    is_check: bool = True


def own(tech: str) -> ConditionData:
    return ConditionData(f"Own {tech}", ((tech,),), is_check=False)


class MissionData(NamedTuple):
    readable_name: str
    tier: int
    stages: tuple[tuple[ConditionData, ...], ...]


mission_table: dict[str, MissionData] = {
    "ParkRating1": MissionData("Get Your First Star!", tier=0, stages=(
        (
            ConditionData("Sell Ticket x 15"),
            ConditionData("Have 1 trash bin", (having_trash_bin_lvl0,)),
            ConditionData("Have 2 showers", (having_showers_lvl0,)),
        ),
    )),
    "ParkRating1_5": MissionData("Road to the Second Star", tier=1, stages=(
        (ConditionData("Clear Trash x 20"),),
        (
            ConditionData("Repaired Buildings x 10"),
            ConditionData("Cleaned Buildings x 10"),
        ),
        (own("Watergun_1"),),
        (
            ConditionData("Spread love with watergun x 10"),
            ConditionData("Deal with 5 Smelly visitors"),
        ),
        (own("Tips_1"),),
        (ConditionData("Build 1 lemonade stand", (("Drink_Stall_1",),)),),
        (ConditionData("Sell Lemonade x 10"),),
        (own("Trash_Bag_1"),),
        (own("Park_Size_1"),),
        (ConditionData("Buy 15 techs in total"),),
        (ConditionData("Have 5 lounges (level 1 or more)", (having_lounge_lvl1,)),),
    )),
    "ParkRating2": MissionData("Get Your Second Star!", tier=1, stages=(
        (
            ConditionData("Earn $6,000"),
            ConditionData("Have 2 pools (level 1 or more)", (having_pool_lvl1,)),
            ConditionData("Have 1 slide (level 1 or more)", (having_slide_lvl1,)),
            ConditionData("Have 125 decoration points", (("Decorations_Park_1",),)),
        ),
    )),
    "ParkRating2_5": MissionData("Road to the Third Star", tier=2, stages=(
        (ConditionData("Deal with 10 TicketCheater visitors"),),
        (own("Paint_Brush_2"),),
        (ConditionData("Make the floor more beautiful x 30"),),
        (ConditionData("Clean graffiti from Vandals x 5"),),
        (ConditionData("Visit the Museum x 1"),),
        (own("Ticket_Machines_1"),),
        (ConditionData("Sell Ticket x 50"),),
        (ConditionData("Have 5 trash bins (level 2 or more)", (having_trash_bin_lvl2,)),),
        (ConditionData("Empty your Trash Bins x 5"),),
        (ConditionData("Have 3 showers (level 1 or more)", (having_showers_lvl1,)),),
        (own("Food_Vending_Machine_1"),),
        (ConditionData("Build 1 snack vending machine", (("Food_Vending_Machine_1",),)),),
        (ConditionData("Sell items via your vending machines x 15"),),
        (ConditionData("Buy 30 techs in total"),),
        (ConditionData("Repaired Buildings x 20"),),
    )),
    "ParkRating3": MissionData("Get Your Third Star!", tier=2, stages=(
        (
            own("Park_Size_2"),
            ConditionData("Have 10 lounges (level 2 or more)", (having_lounge_lvl2,)),
            ConditionData("Have 2 pools (level 2 or more)", (having_pool_lvl2,)),
            ConditionData("Deal with 5 Pervert visitors"),
            ConditionData("Mop up puddles x 15"),
            ConditionData("Have 500 decoration points", (("Decorations_Park_2",),)),
        ),
    )),
    "ParkRating3_5": MissionData("Road to the Fourth Star", tier=3, stages=(
        (ConditionData("Use the printer to print out flyers and give them to pedestrians x 20"),),
        (ConditionData("Collect research points from Smart Guy x 10"),),
        (own("Lounges_3"),),
        (own("Poster_Marketing"),),
        (ConditionData("Buy Posters in the Shop x 1"),),
        (ConditionData("Hang the posters around town x 3"),),
        (own("Drink_Vending_1"),),
        (ConditionData("Build 1 drink vending machine", (("Drink_Vending_1",),)),),
        (ConditionData("Sell items via your vending machines x 30"),),
        (own("Tazer_1"),),
        (ConditionData("Taze nasty guests x 15"),),
        (ConditionData("Buy 50 techs in total"),),
        (ConditionData("Earn $25,000"),),
    )),
    "ParkRating4": MissionData("Get Your Fourth Star!", tier=3, stages=(
        (
            ConditionData("Empty your Trash Bins x 10"),
            ConditionData("Have 2 slides (level 3 or more)", (having_slide_lvl3,)),
            ConditionData("Have 3 diving boards (level 3 or more)", (having_diving_board_lvl3,)),
            ConditionData("Save drowning guests x 5"),
            ConditionData("Have 1000 decoration points", (("Decorations_Park_3",),)),
        ),
    )),
    "ParkRating4_5": MissionData("Road to the Fifth Star", tier=4, stages=(
        (ConditionData("Sell Ticket x 100"),),
        (ConditionData("Pick up the dropped money from the rich guests x 15"),),
        (own("Run_1"),),
        (ConditionData("Deal with 20 Smelly visitors"),),
        (own("Food_Stall_2"),),
        (ConditionData("Build 1 ice cream stand", (("Food_Stall_2",),)),),
        (ConditionData("Sell Ice Cream x 20"),),
        (own("Trash_Bag_3"),),
        (ConditionData("Suck trash x 25"),),
        (ConditionData("Buy 75 techs in total"),),
        (ConditionData("Cleaned Buildings x 50"),),
    )),
    "ParkRating5": MissionData("Get Your Fifth Star!", tier=4, stages=(
        (
            ConditionData("Earn $500,000"),
            ConditionData("Have 2 pools (level 4 or more)", (having_pool_lvl4,)),
            ConditionData("Have 2 slides (level 4 or more)", (having_slide_lvl4,)),
            ConditionData("Have 2500 decoration points", (("Decorations_Park_4",),)),
        ),
    )),
    "ParkRating6": MissionData("Get Your Diamond Stars!", tier=5, stages=(
        (
            ConditionData("Earn $1,000,000"),
            ConditionData("Have 1 wonder (level 6 or more)", (having_slide_wonder,)),
            ConditionData("Have 7500 decoration points"),
        ),
    )),
    "2_Random_CleanBuildingsPlayer_Aztec": MissionData("Temple Restoration", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 20"),),
    )),
    "2_Random_CleanTrash_Aztec": MissionData("Temple Purge", tier=2, stages=(
        (ConditionData("Clear Trash x 20"),),
    )),
    "2_Random_CleanedSmelly_Aztec": MissionData("Purify the Unclean", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 10"),),
    )),
    "2_Random_DrowningSaved_Aztec": MissionData("Water Rescue", tier=2, stages=(
        (ConditionData("Save drowning guests x 5"),),
    )),
    "2_Random_EarnMoney_Aztec": MissionData("Collect Tribute", tier=2, stages=(
        (ConditionData("Earn $10,000"),),
    )),
    "2_Random_GiveFlyers_Aztec": MissionData("Sacred Scrolls", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 9"),),
    )),
    "2_Random_GraffitiRemoved_Aztec": MissionData("Purify the Walls", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 5"),),
    )),
    "2_Random_HealedVisitors_Aztec": MissionData("Divine Healing", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 3"),),
    )),
    "2_Random_MopPuddles_Aztec": MissionData("Dry the Temple", tier=2, stages=(
        (ConditionData("Mop up puddles x 20"),),
    )),
    "2_Random_PaintVisitors_Aztec": MissionData("Ritual Colors", tier=2, stages=(
        (ConditionData("Paint guests x 5"),),
    )),
    "2_Random_PanickingSaved_Aztec": MissionData("Calm the Spirits", tier=2, stages=(
        (ConditionData("Save panicking guests x 5"),),
    )),
    "2_Random_RepairBuildingsPlayer_Aztec": MissionData("Temple Repairs", tier=2, stages=(
        (ConditionData("Repaired Buildings x 20"),),
    )),
    "2_Random_SellTicket_Aztec": MissionData("Temple Entry", tier=2, stages=(
        (ConditionData("Sell Ticket x 30"),),
    )),
    "3_Random_EarnMoney_Aztec": MissionData("Collect Tribute", tier=2, stages=(
        (ConditionData("Earn $20,000"),),
    )),
    "3_Random_TazeBadVisitors_Aztec": MissionData("Divine Judgment", tier=3, stages=(
        (ConditionData("Taze nasty guests x 10"),),
    )),
    "4_Random_CleanBuildingsPlayer_Aztec": MissionData("Temple Restoration", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 50"),),
    )),
    "4_Random_CleanTrash_Aztec": MissionData("Temple Purge", tier=2, stages=(
        (ConditionData("Clear Trash x 50"),),
    )),
    "4_Random_CleanedSmelly_Aztec": MissionData("Purify the Unclean", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 20"),),
    )),
    "4_Random_DrowningSaved_Aztec": MissionData("Water Rescue", tier=2, stages=(
        (ConditionData("Save drowning guests x 10"),),
    )),
    "4_Random_EarnMoney_Aztec": MissionData("Collect Tribute", tier=2, stages=(
        (ConditionData("Earn $50,000"),),
    )),
    "4_Random_GiveFlyers_Aztec": MissionData("Sacred Scrolls", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 18"),),
    )),
    "4_Random_GraffitiRemoved_Aztec": MissionData("Purify the Walls", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 10"),),
    )),
    "4_Random_HealedVisitors_Aztec": MissionData("Divine Healing", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 6"),),
    )),
    "4_Random_MopPuddles_Aztec": MissionData("Dry the Temple", tier=2, stages=(
        (ConditionData("Mop up puddles x 60"),),
    )),
    "4_Random_PaintVisitors_Aztec": MissionData("Ritual Colors", tier=2, stages=(
        (ConditionData("Paint guests x 10"),),
    )),
    "4_Random_PanickingSaved_Aztec": MissionData("Calm the Spirits", tier=2, stages=(
        (ConditionData("Save panicking guests x 12"),),
    )),
    "4_Random_RelaxHottub_Aztec": MissionData("Sacred Bath", tier=4, stages=(
        (ConditionData("Relax guests in Hot Tubs x 15"),),
    )),
    "4_Random_RelaxSauna_Aztec": MissionData("Sacred Steam", tier=4, stages=(
        (ConditionData("Relax guests in Saunas x 15"),),
    )),
    "4_Random_RepairBuildingsPlayer_Aztec": MissionData("Temple Repairs", tier=2, stages=(
        (ConditionData("Repaired Buildings x 50"),),
    )),
    "4_Random_SellTicket_Aztec": MissionData("Temple Entry", tier=2, stages=(
        (ConditionData("Sell Ticket x 70"),),
    )),
    "4_Random_ThrowChlorine_Aztec": MissionData("Ritual Purification", tier=4, stages=(
        (ConditionData("Clear dirty water with Chlorine x 5"),),
    )),
    "4_Random_TrashRecycled_Aztec": MissionData("Sacred Recycling", tier=5, stages=(
        (ConditionData("Burn trash bags in recycle dumpster x 20"),),
    )),
    "5_Random_EarnMoney_Aztec": MissionData("Collect Tribute", tier=2, stages=(
        (ConditionData("Earn $150,000"),),
    )),
    "2_Random_CleanBuildingsPlayer_Fantasy": MissionData("Dust Be Gone!", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 20"),),
    )),
    "2_Random_CleanTrash_Fantasy": MissionData("Messy Spell", tier=2, stages=(
        (ConditionData("Clear Trash x 20"),),
    )),
    "2_Random_CleanedSmelly_Fantasy": MissionData("Swamp Incident", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 10"),),
    )),
    "2_Random_DrowningSaved_Fantasy": MissionData("Hero in a Hurry", tier=2, stages=(
        (ConditionData("Save drowning guests x 5"),),
    )),
    "2_Random_EarnMoney_Fantasy": MissionData("Dragon's Hoard", tier=2, stages=(
        (ConditionData("Earn $10,000"),),
    )),
    "2_Random_GiveFlyers_Fantasy": MissionData("Hear Ye, Hear Ye!", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 9"),),
    )),
    "2_Random_GraffitiRemoved_Fantasy": MissionData("Forbidden Spell", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 5"),),
    )),
    "2_Random_HealedVisitors_Fantasy": MissionData("Heroes Need Healing Too", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 3"),),
    )),
    "2_Random_MopPuddles_Fantasy": MissionData("Castle Leak", tier=2, stages=(
        (ConditionData("Mop up puddles x 20"),),
    )),
    "2_Random_PaintVisitors_Fantasy": MissionData("Splash of Magic", tier=2, stages=(
        (ConditionData("Paint guests x 5"),),
    )),
    "2_Random_PanickingSaved_Fantasy": MissionData("Knightmare Fuel", tier=2, stages=(
        (ConditionData("Save panicking guests x 5"),),
    )),
    "2_Random_RepairBuildingsPlayer_Fantasy": MissionData("Battle Damage", tier=2, stages=(
        (ConditionData("Repaired Buildings x 20"),),
    )),
    "2_Random_SellTicket_Fantasy": MissionData("Scroll to Enter", tier=2, stages=(
        (ConditionData("Sell Ticket x 30"),),
    )),
    "3_Random_EarnMoney_Fantasy": MissionData("Dragon's Hoard", tier=2, stages=(
        (ConditionData("Earn $20,000"),),
    )),
    "3_Random_FindCrystals_Fantasy": MissionData("Missing Crystals", tier=3, stages=(
        (ConditionData("Find crystals in the park x 3"),),
    )),
    "3_Random_FlyRings_Fantasy": MissionData("The Art of Flying", tier=3, stages=(
        (ConditionData("Fly through the rings x 10"),),
    )),
    "3_Random_TazeBadVisitors_Fantasy": MissionData("Shocking Spell", tier=3, stages=(
        (ConditionData("Taze nasty guests x 10"),),
    )),
    "3_Random_WandExpelBadVisitors_Fantasy": MissionData("Magical Eviction", tier=3, stages=(
        (ConditionData("Expel bad visitors with the Magic Wand x 5"),),
    )),
    "4_Random_CleanBuildingsPlayer_Fantasy": MissionData("Dust Be Gone!", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 50"),),
    )),
    "4_Random_CleanTrash_Fantasy": MissionData("Messy Spell", tier=2, stages=(
        (ConditionData("Clear Trash x 50"),),
    )),
    "4_Random_CleanedSmelly_Fantasy": MissionData("Swamp Incident", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 20"),),
    )),
    "4_Random_DrowningSaved_Fantasy": MissionData("Hero in a Hurry", tier=2, stages=(
        (ConditionData("Save drowning guests x 10"),),
    )),
    "4_Random_EarnMoney_Fantasy": MissionData("Dragon's Hoard", tier=2, stages=(
        (ConditionData("Earn $50,000"),),
    )),
    "4_Random_GiveFlyers_Fantasy": MissionData("Hear Ye, Hear Ye!", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 18"),),
    )),
    "4_Random_GraffitiRemoved_Fantasy": MissionData("Forbidden Spell", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 10"),),
    )),
    "4_Random_HealedVisitors_Fantasy": MissionData("Heroes Need Healing Too", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 6"),),
    )),
    "4_Random_MopPuddles_Fantasy": MissionData("Castle Leak", tier=2, stages=(
        (ConditionData("Mop up puddles x 60"),),
    )),
    "4_Random_PaintVisitors_Fantasy": MissionData("Splash of Magic", tier=2, stages=(
        (ConditionData("Paint guests x 10"),),
    )),
    "4_Random_PanickingSaved_Fantasy": MissionData("Knightmare Fuel", tier=2, stages=(
        (ConditionData("Save panicking guests x 12"),),
    )),
    "4_Random_RelaxHottub_Fantasy": MissionData("Cozy Cauldron", tier=4, stages=(
        (ConditionData("Relax guests in Hot Tubs x 15"),),
    )),
    "4_Random_RelaxSauna_Fantasy": MissionData("Great Unwind", tier=4, stages=(
        (ConditionData("Relax guests in Saunas x 15"),),
    )),
    "4_Random_RepairBuildingsPlayer_Fantasy": MissionData("Battle Damage", tier=2, stages=(
        (ConditionData("Repaired Buildings x 50"),),
    )),
    "4_Random_SellTicket_Fantasy": MissionData("Scroll to Enter", tier=2, stages=(
        (ConditionData("Sell Ticket x 70"),),
    )),
    "4_Random_ThrowChlorine_Fantasy": MissionData("Splash of Alchemy", tier=4, stages=(
        (ConditionData("Clear dirty water with Chlorine x 5"),),
    )),
    "4_Random_TrashRecycled_Fantasy": MissionData("Rubbish Alchemy", tier=4, stages=(
        (ConditionData("Burn trash bags in recycle dumpster x 20"),),
    )),
    "5_Random_EarnMoney_Fantasy": MissionData("Dragon's Hoard", tier=2, stages=(
        (ConditionData("Earn $150,000"),),
    )),
    "2_Random_CleanBuildingsPlayer_Ocean": MissionData("Coastal Upkeep", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 20"),),
    )),
    "2_Random_CleanTrash_Ocean": MissionData("Ocean Sweep", tier=2, stages=(
        (ConditionData("Clear Trash x 20"),),
    )),
    "2_Random_CleanedSmelly_Ocean": MissionData("Fresh Sea Breeze", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 10"),),
    )),
    "2_Random_DrowningSaved_Ocean": MissionData("Ocean Rescue", tier=2, stages=(
        (ConditionData("Save drowning guests x 5"),),
    )),
    "2_Random_EarnMoney_Ocean": MissionData("Ocean Fortune", tier=2, stages=(
        (ConditionData("Earn $10,000"),),
    )),
    "2_Random_GiveFlyers_Ocean": MissionData("Tide Announcements", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 9"),),
    )),
    "2_Random_GraffitiRemoved_Ocean": MissionData("Wash the Wall", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 5"),),
    )),
    "2_Random_HealedVisitors_Ocean": MissionData("Ocean Recovery", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 3"),),
    )),
    "2_Random_MopPuddles_Ocean": MissionData("Dry the Shoreline", tier=2, stages=(
        (ConditionData("Mop up puddles x 20"),),
    )),
    "2_Random_PaintVisitors_Ocean": MissionData("Coral Colors", tier=2, stages=(
        (ConditionData("Paint guests x 5"),),
    )),
    "2_Random_PanickingSaved_Ocean": MissionData("Calm the Waves", tier=2, stages=(
        (ConditionData("Save panicking guests x 5"),),
    )),
    "2_Random_RepairBuildingsPlayer_Ocean": MissionData("Coastal Repairs", tier=2, stages=(
        (ConditionData("Repaired Buildings x 20"),),
    )),
    "2_Random_SellTicket_Ocean": MissionData("Ocean Pass", tier=2, stages=(
        (ConditionData("Sell Ticket x 30"),),
    )),
    "3_Random_EarnMoney_Ocean": MissionData("Ocean Fortune", tier=2, stages=(
        (ConditionData("Earn $20,000"),),
    )),
    "3_Random_TazeBadVisitors_Ocean": MissionData("Ocean Enforcement", tier=3, stages=(
        (ConditionData("Taze nasty guests x 10"),),
    )),
    "4_Random_CleanBuildingsPlayer_Ocean": MissionData("Coastal Upkeep", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 50"),),
    )),
    "4_Random_CleanTrash_Ocean": MissionData("Ocean Sweep", tier=2, stages=(
        (ConditionData("Clear Trash x 50"),),
    )),
    "4_Random_CleanedSmelly_Ocean": MissionData("Fresh Sea Breeze", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 20"),),
    )),
    "4_Random_DrowningSaved_Ocean": MissionData("Ocean Rescue", tier=2, stages=(
        (ConditionData("Save drowning guests x 10"),),
    )),
    "4_Random_EarnMoney_Ocean": MissionData("Ocean Fortune", tier=2, stages=(
        (ConditionData("Earn $50,000"),),
    )),
    "4_Random_GiveFlyers_Ocean": MissionData("Tide Announcements", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 18"),),
    )),
    "4_Random_GraffitiRemoved_Ocean": MissionData("Wash the Wall", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 10"),),
    )),
    "4_Random_HealedVisitors_Ocean": MissionData("Ocean Recovery", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 6"),),
    )),
    "4_Random_MopPuddles_Ocean": MissionData("Dry the Shoreline", tier=2, stages=(
        (ConditionData("Mop up puddles x 60"),),
    )),
    "4_Random_PaintVisitors_Ocean": MissionData("Coral Colors", tier=2, stages=(
        (ConditionData("Paint guests x 10"),),
    )),
    "4_Random_PanickingSaved_Ocean": MissionData("Calm the Waves", tier=2, stages=(
        (ConditionData("Save panicking guests x 12"),),
    )),
    "4_Random_RelaxHottub_Ocean": MissionData("Tide Retreat", tier=4, stages=(
        (ConditionData("Relax guests in Hot Tubs x 15"),),
    )),
    "4_Random_RelaxSauna_Ocean": MissionData("Ocean Retreat", tier=4, stages=(
        (ConditionData("Relax guests in Saunas x 15"),),
    )),
    "4_Random_RepairBuildingsPlayer_Ocean": MissionData("Coastal Repairs", tier=2, stages=(
        (ConditionData("Repaired Buildings x 50"),),
    )),
    "4_Random_SellTicket_Ocean": MissionData("Ocean Pass", tier=2, stages=(
        (ConditionData("Sell Ticket x 70"),),
    )),
    "4_Random_ThrowChlorine_Ocean": MissionData("Crystal Waters", tier=4, stages=(
        (ConditionData("Clear dirty water with Chlorine x 5"),),
    )),
    "4_Random_TrashRecycled_Ocean": MissionData("Ocean Renewal", tier=4, stages=(
        (ConditionData("Burn trash bags in recycle dumpster x 20"),),
    )),
    "5_Random_EarnMoney_Ocean": MissionData("Ocean Fortune", tier=2, stages=(
        (ConditionData("Earn $150,000"),),
    )),
    "2_Random_CleanBuildingsPlayer_Pirate": MissionData("Harbor Maintenance", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 20"),),
    )),
    "2_Random_CleanTrash_Pirate": MissionData("Swab the Deck", tier=2, stages=(
        (ConditionData("Clear Trash x 20"),),
    )),
    "2_Random_CleanedSmelly_Pirate": MissionData("Freshen the Crew", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 10"),),
    )),
    "2_Random_DrowningSaved_Pirate": MissionData("Man Overboard", tier=2, stages=(
        (ConditionData("Save drowning guests x 5"),),
    )),
    "2_Random_EarnMoney_Pirate": MissionData("Fill the Coffers", tier=2, stages=(
        (ConditionData("Earn $10,000"),),
    )),
    "2_Random_GiveFlyers_Pirate": MissionData("Port Promotion", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 9"),),
    )),
    "2_Random_GraffitiRemoved_Pirate": MissionData("Scrub the Scrawl", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 5"),),
    )),
    "2_Random_HealedVisitors_Pirate": MissionData("Crew Restored", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 3"),),
    )),
    "2_Random_MopPuddles_Pirate": MissionData("Dry the Deck", tier=2, stages=(
        (ConditionData("Mop up puddles x 20"),),
    )),
    "2_Random_PaintVisitors_Pirate": MissionData("Festival Colors", tier=2, stages=(
        (ConditionData("Paint guests x 5"),),
    )),
    "2_Random_PanickingSaved_Pirate": MissionData("Calm the Crew", tier=2, stages=(
        (ConditionData("Save panicking guests x 5"),),
    )),
    "2_Random_RepairBuildingsPlayer_Pirate": MissionData("Harbor Repairs", tier=2, stages=(
        (ConditionData("Repaired Buildings x 20"),),
    )),
    "2_Random_SellTicket_Pirate": MissionData("Boarding Pass", tier=2, stages=(
        (ConditionData("Sell Ticket x 30"),),
    )),
    "3_Random_EarnMoney_Pirate": MissionData("Fill the Coffers", tier=2, stages=(
        (ConditionData("Earn $20,000"),),
    )),
    "3_Random_TazeBadVisitors_Pirate": MissionData("Shock the Scoundrels", tier=3, stages=(
        (ConditionData("Taze nasty guests x 10"),),
    )),
    "4_Random_CleanBuildingsPlayer_Pirate": MissionData("Harbor Maintenance", tier=2, stages=(
        (ConditionData("Cleaned Buildings x 50"),),
    )),
    "4_Random_CleanTrash_Pirate": MissionData("Swab the Deck", tier=2, stages=(
        (ConditionData("Clear Trash x 50"),),
    )),
    "4_Random_CleanedSmelly_Pirate": MissionData("Freshen the Crew", tier=2, stages=(
        (ConditionData("Clean smelly guests with the Water Gun x 20"),),
    )),
    "4_Random_DrowningSaved_Pirate": MissionData("Man Overboard", tier=2, stages=(
        (ConditionData("Save drowning guests x 10"),),
    )),
    "4_Random_EarnMoney_Pirate": MissionData("Fill the Coffers", tier=2, stages=(
        (ConditionData("Earn $50,000"),),
    )),
    "4_Random_GiveFlyers_Pirate": MissionData("Port Promotion", tier=2, stages=(
        (ConditionData("Give flyers to pedestrians x 18"),),
    )),
    "4_Random_GraffitiRemoved_Pirate": MissionData("Scrub the Scrawl", tier=2, stages=(
        (ConditionData("Clean graffiti from Vandals x 10"),),
    )),
    "4_Random_HealedVisitors_Pirate": MissionData("Crew Restored", tier=2, stages=(
        (ConditionData("Save visitors with the Injector x 6"),),
    )),
    "4_Random_MopPuddles_Pirate": MissionData("Dry the Deck", tier=2, stages=(
        (ConditionData("Mop up puddles x 60"),),
    )),
    "4_Random_PaintVisitors_Pirate": MissionData("Festival Colors", tier=2, stages=(
        (ConditionData("Paint guests x 10"),),
    )),
    "4_Random_PanickingSaved_Pirate": MissionData("Calm the Crew", tier=2, stages=(
        (ConditionData("Save panicking guests x 12"),),
    )),
    "4_Random_RelaxHottub_Pirate": MissionData("Captain's Soak", tier=4, stages=(
        (ConditionData("Relax guests in Hot Tubs x 15"),),
    )),
    "4_Random_RelaxSauna_Pirate": MissionData("Captain's Steam", tier=4, stages=(
        (ConditionData("Relax guests in Saunas x 15"),),
    )),
    "4_Random_RepairBuildingsPlayer_Pirate": MissionData("Harbor Repairs", tier=2, stages=(
        (ConditionData("Repaired Buildings x 50"),),
    )),
    "4_Random_SellTicket_Pirate": MissionData("Boarding Pass", tier=2, stages=(
        (ConditionData("Sell Ticket x 70"),),
    )),
    "4_Random_ThrowChlorine_Pirate": MissionData("Purify the Waters", tier=4, stages=(
        (ConditionData("Clear dirty water with Chlorine x 5"),),
    )),
    "4_Random_TrashRecycled_Pirate": MissionData("Reclaimed Booty", tier=4, stages=(
        (ConditionData("Burn trash bags in recycle dumpster x 20"),),
    )),
    "5_Random_EarnMoney_Pirate": MissionData("Fill the Coffers", tier=2, stages=(
        (ConditionData("Earn $150,000"),),
    )),
    "VisitTheMuseum": MissionData("Adventure awaits", tier=0, stages=(
        (ConditionData("Visit the Museum x 1"),),
    )),
    "VisitYogi": MissionData("In Search of Inner Peace", tier=0, stages=(
        (ConditionData("Visit Yogi x 1"),),
    )),
    "WellnessMission1": MissionData("Path of Slight Enlightenment", tier=3, stages=(
        (ConditionData("Clear trash by yourself x 20"),),
        (ConditionData("Have 10 fountains", (having_fountains,)),),
        (ConditionData("Relax guests in Hot Tubs x 20"),),
        (ConditionData("Clear dirty water with Chlorine x 5"),),
        (ConditionData("Relax guests in Saunas x 20"),),
        (ConditionData("Have 20 lounges (level 3 or more)", (having_lounge_lvl3,)),),
    )),
    "WellnessMission2": MissionData("May the Steam Be With You", tier=4, stages=(
        (ConditionData("Mop up puddles by yourself x 20"),),
        (ConditionData("Have 30 greenerys", (having_greenery,)),),
        (ConditionData("Serve guests in Hot Tubs in a row without mistakes x 10"),),
        (ConditionData("Keep the pools clean for 3 days in a row"),),
        (ConditionData("Burn trash bags in recycle dumpster x 10"),),
        (ConditionData("Have 30 lights", (having_light,)),),
        (ConditionData("Cool down people on fire x 5"),),
        (ConditionData("Relax guests in Saunas x 50"),),
    )),
    "WellnessMission3": MissionData("Zen and the Art of Pool Maintenance", tier=5, stages=(
        (ConditionData("Find and bring back Zen Towel x 1"),),
        (ConditionData("Channel energy through guests x 30"),),
        (ConditionData("Relax guests in Hot Tubs x 50"),),
        (ConditionData("Have 30 stones", (having_stone,)),),
        (ConditionData("Have 30 umbrellas (level 3 or more)", (having_umbrella_lvl3,)),),
        (ConditionData("Serve guests in Saunas in a row without mistakes x 10"),),
    )),
    "WellnessMission_END": MissionData("Zen and the Art of Pool Maintenance", tier=5, stages=(
        (ConditionData("Give $500,000 to Yogi"),),
    )),
}

star_missions: dict[str, MissionData] = {
    key: mission for key, mission in mission_table.items() if key.startswith("ParkRating")
}
