from BaseClasses import CollectionState, ItemClassification
from rule_builder.rules import *

from .constants import *
from .data_rooms import rooms, core_rooms, classrooms, room_layout_lists, all_areas
from .data_items import *
from .rules import CanReachItemLocation, CanReachRegionsFromList, ShowroomRule, CanReachAllLocations, SeenRule, MechanariumDoorRule,  DarkRoomRule, CarTrunkRule, AdvancedExperimentRule, TradingPostRule, UpgradedRoomRule, DigSpotRule, LavatoryRule, TrunkRule, CommissaryRule, SpiralOfStarsRule, ShelteredRule, PlanetariumRule, complex_logic_filter, HasCoins, ComboItemRule, rare_logic_filter, SledgeHammerNotFromToolshedRule
from .options import GoalType, TrophySanity, SpecialShopSanity, SanctumsShuffled

directory_rooms = [x for x in rooms if x not in core_rooms and x not in [SECRET_GARDEN, ROOM_8] and x not in classrooms] + ["Progressive Classroom"]

# Not implemented, but all are controlled by trophy sanity
trophies = {
    "Full House Trophy": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_RULE_SIMPLE_COMMON: HasFromList(*(directory_rooms + [SECRET_GARDEN_KEY, KEY_8]), count=43),
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Trophy of Invention": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(BURNING_GLASS) & CanReachItemLocation(DETECTOR_SHOVEL) & CanReachItemLocation(DOWSING_ROD) & CanReachItemLocation(ELECTROMAGNET) & CanReachItemLocation(JACK_HAMMER) & CanReachItemLocation(LUCKY_PURSE) & CanReachItemLocation(PICK_SOUND_AMPLIFIER) & CanReachItemLocation(POWER_HAMMER),
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Trophy of Drafting": {
        LOCATION_ID_KEY: all_areas[MAIL_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: MAIL_ROOM,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegionsFromList(*[x for x in rooms if rooms[x][ROOM_LAYOUT_TYPE_KEY] == ROOM_LAYOUT_TYPE_D and not rooms[x][OUTER_ROOM_KEY] and x not in core_rooms and x not in [MECHANARIUM]], count=20), # Mechanarium is a dead end for pathing, but doesn't count for the trophy
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
        # TODO: Needs a certain number of Ts/Xs; Secret Passage also counts as a dead end and would reduce the required number of Ts by 1 or Xs by 0.5
    },
    "Trophy of Wealth": {
        LOCATION_ID_KEY: all_areas[SHOWROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SHOWROOM,
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("Trophy of Wealth"), 
        LOCATION_SHOP_COST: {f"{SHOWROOM} - Trophy of Wealth": 300}, # for now, this is an estimate on the amount of money needed to buy this and all other items from the Showroom.
        OPTIONS_REQUIREMENT: lambda world: utils.is_trophy_sanity(world) and world.options.item_logic_mode.value <= 1,
        # Will need to be reworked with cost rando to be the cost + the min cost to buy out showroom
    },
    "Inheritance Trophy": {
        LOCATION_ID_KEY: all_areas[ROOM_46][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ROOM_46,
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Bullseye Trophy": {
        LOCATION_ID_KEY: all_areas[BILLIARD_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: BILLIARD_ROOM,
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "A Logical Trophy": {
        LOCATION_ID_KEY: all_areas[PARLOR][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: PARLOR,
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Trophy 8": {
        LOCATION_ID_KEY: all_areas[ROOM_8][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ROOM_8,
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Explorer's Trophy": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_RULE_SIMPLE_COMMON:  CanReachRegionsFromList(*[x for x in room_layout_lists[INNER_ROOM_KEY] if x not in core_rooms], count=(len(room_layout_lists[INNER_ROOM_KEY]) - len(core_rooms))),
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Trophy of Sigils": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_RULE_SIMPLE_COMMON: Filtered(CanReachAllLocations(*[f"Sanctum Solve - {s}" for s in SANCTUMS]), options=[OptionFilter(SanctumsShuffled, True)]) | Filtered(CanReachAllLocations(*[f"Sanctum Solve - Sanctum {i+1}" for i in range(8)]), options=[OptionFilter(SanctumsShuffled, False)]),
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Diploma Trophy": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_RULE_SIMPLE_COMMON: Has("Progressive Classroom", count=9),
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    }

    # For if we add new game+ trophies, mostly here for completeness sake
    # "Dare Bird Trophy": {
    #     LOCATION_ID_KEY: get_room_location_id(ROOM_46) + 1,
    #     LOCATION_ROOM_KEY: ROOM_46,
    # },
    # "Cursed Trophy": {
    #     LOCATION_ID_KEY: get_room_location_id(ROOM_46) + 2,
    #     LOCATION_ROOM_KEY: ROOM_46,
    # },
    # "Day One Trophy": {
    #     LOCATION_ID_KEY: get_room_location_id(ROOM_46) + 3,
    #     LOCATION_ROOM_KEY: ROOM_46,
    # },
    # "Trophy of Speed": {
    #     LOCATION_ID_KEY: get_room_location_id(ROOM_46) + 4,
    #     LOCATION_ROOM_KEY: ROOM_46,
    # }
    # "Trophy of Trophies": {
    #     LOCATION_ID_KEY: get_room_location_id(TROPHY_ROOM) + 0,
    #     LOCATION_ROOM_KEY: TROPHY_ROOM,
    #     LOCATION_RULE_SIMPLE_COMMON: lambda state, world: all(state.can_reach_location(trophy, world.player) for trophy in [
    #             "Full House Trophy",
    #             "Trophy of Invention",
    #             "Trophy of Drafting",
    #             "Trophy of Wealth",
    #             "Inheritance Trophy",
    #             "Bullseye Trophy",
    #             "A Logical Trophy",
    #             "Trophy 8",
    #             "Explorer's Trophy",
    #             "Trophy of Sigils",
    #             "Diploma Trophy",
    #             "Dare Bird Trophy",
    #             "Cursed Trophy",
    #             "Day One Trophy",
    #             "Trophy of Speed"
    #         ]
    #     )
    # }
}

safes_and_small_gates = {
    "Red Letter 4": { # Boudoir Safe
        LOCATION_ID_KEY: all_areas[BOUDOIR][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: BOUDOIR,
    },
    "Red Letter 5": { # Drafting Studio Safe
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(MAGNIFYING_GLASS),
    },
    "Red Letter SIX": { # Drawing Room Safe
        LOCATION_ID_KEY: all_areas[DRAWING_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: DRAWING_ROOM,
    },
    "Red Letter ∞": { # Office Safe
        LOCATION_ID_KEY: all_areas[OFFICE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: OFFICE,
    },
    "Red Letter 2": { # Study Safe
        LOCATION_ID_KEY: all_areas[STUDY][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: STUDY,
    },
    "Red Letter 1": { # Underpass
        LOCATION_ID_KEY: all_areas[THE_UNDERPASS][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: THE_UNDERPASS,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(BOILER_ROOM),
        # lambda state, world: state.can_reach_region(BOILER_ROOM, world.player) and can_reach_with_dares(world, BOILER_ROOM, "Region")
    },
    "Red Letter VII": { # Shelter Safe
        LOCATION_ID_KEY: all_areas[SHELTER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SHELTER,
    },
    "Orchard Gate": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: CAMPSITE,
    }
}

aries_court_mora_jai_boxes = {
    f"Aries Court Mora Jai Box {n}": {
        LOCATION_ID_KEY: all_areas[ARIES_COURT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + n,
        LOCATION_ROOM_KEY: ARIES_COURT,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: ASCEND_GOAL,
    } for n in range(1, 9)
}

mora_jai_boxes = {
    "Master Bedroom Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[MASTER_BEDROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: MASTER_BEDROOM,
    },
    "Closed Exhibit Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[CLOSED_EXHIBIT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: CLOSED_EXHIBIT,
    },
    "Underpass Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[THE_UNDERPASS][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: THE_UNDERPASS,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(BOILER_ROOM),
        # lambda state, world: state.can_reach_region(BOILER_ROOM, world.player) and can_reach_with_dares(world, BOILER_ROOM, "Region")
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Tomb Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[TOMB][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TOMB,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS),
            CanReachItemLocation(TORCH)
        ),
    },
    "Trading Post Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[TRADING_POST][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TRADING_POST,
    },
    "Tunnel Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[TUNNEL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TUNNEL,
    },
    "Solarium Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[SOLARIUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SOLARIUM,
    },
    "Lost & Found Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[LOST_AND_FOUND][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: LOST_AND_FOUND,
    },
    "Throne of the Blue Prince Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[THRONE_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: THRONE_ROOM,
        LOCATION_RULE_SIMPLE_COMMON: Has("Ascend The Throne"),
        MIN_GOAL: TUNNEL_GOAL,
    },
    "Arch Aries Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[ARCH_ARIES_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ARCH_ARIES_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Corarica Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[CORARICA_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: CORARICA_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Eraja Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[ERAJA_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ERAJA_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Fenn Aries Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[FENN_ARIES_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: FENN_ARIES_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Mora Jai Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[MORA_JAI_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: MORA_JAI_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Orinda Aries Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[ORINDA_ARIES_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ORINDA_ARIES_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Verra Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[VERRA_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: VERRA_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    },
    "Nuance Sanctum Mora Jai Box": {
        LOCATION_ID_KEY: all_areas[NUANCE_SANCTUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: NUANCE_SANCTUM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    }
} | aries_court_mora_jai_boxes
# not adding atelier boxes, since they are basically already at the latest goal

drafting_studio_additions = {
    "Floorplan - Dovecote": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: DOVECOTE
    },
    "Floorplan - Kennel": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: THE_KENNEL
    },
    "Floorplan - Clock Tower": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: CLOCK_TOWER
    },
    "Floorplan - Classroom": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: CLASSROOM_EXAM
    },
    "Floorplan - Solarium": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: SOLARIUM
    },
    "Floorplan - Dormitory": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 6,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: DORMITORY
    },
    "Floorplan - Vestibule": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 7,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: VESTIBULE
    },
    "Floorplan - Casino": {
        LOCATION_ID_KEY: all_areas[DRAFTING_STUDIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 8,
        LOCATION_ROOM_KEY: DRAFTING_STUDIO,
        NONSANITY_LOCATION_KEY: CASINO
    },
}

found_floorplans = {
    "Floorplan - Planetarium": {
        LOCATION_ID_KEY: all_areas[OBSERVATORY][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: OBSERVATORY,
        NONSANITY_LOCATION_KEY: PLANETARIUM
    },
    "Floorplan - Mechanarium": {
        LOCATION_ID_KEY: all_areas[ROTATING_GEAR][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ROTATING_GEAR,
        NONSANITY_LOCATION_KEY: MECHANARIUM
    },
    "Floorplan - Treasure Trove": {
        LOCATION_ID_KEY: all_areas[THE_UNDERPASS][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: THE_UNDERPASS,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(BOILER_ROOM),
        # lambda state, world: state.can_reach_region(BOILER_ROOM, world.player) and can_reach_with_dares(world, BOILER_ROOM, "Region"),
        NONSANITY_LOCATION_KEY: TREASURE_TROVE,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Floorplan - Throne Room": {
        LOCATION_ID_KEY: all_areas[ORINDIAN_RUINS][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ORINDIAN_RUINS,
        NONSANITY_LOCATION_KEY: THRONE_ROOM
    },
    "Floorplan - Tunnel": {
        LOCATION_ID_KEY: all_areas[TUNNEL_AREA_ENTRANCE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TUNNEL_AREA_ENTRANCE,
        NONSANITY_LOCATION_KEY: TUNNEL,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS),
            CanReachItemLocation(TORCH)
        ),
    },
    "Floorplan - Conservatory": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: CAMPSITE,
        NONSANITY_LOCATION_KEY: CONSERVATORY,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(SHOVEL),
    },
    "Floorplan - Lost And Found": {
        LOCATION_ID_KEY: all_areas[BASEMENT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: BASEMENT,
        NONSANITY_LOCATION_KEY: LOST_AND_FOUND,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(SHOVEL),
    },
    "Floorplan - Closed Exhibit": {
        LOCATION_ID_KEY: all_areas[STUDY][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: STUDY,
        NONSANITY_LOCATION_KEY: CLOSED_EXHIBIT
    }
}

floorplans = drafting_studio_additions | found_floorplans

gift_shop_items = {
    "Gift Shop - Mt. Holly Tee": {
        LOCATION_ID_KEY: all_areas[GIFT_SHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: GIFT_SHOP,
        NONSANITY_LOCATION_KEY: MT_HOLLY_TEE,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Gift Shop - Lunch Box": {
        LOCATION_ID_KEY: all_areas[GIFT_SHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: GIFT_SHOP,
        NONSANITY_LOCATION_KEY: GIFT_SHOP_LUNCH_BOX,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Gift Shop - Swim Trunks": {
        LOCATION_ID_KEY: all_areas[GIFT_SHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: GIFT_SHOP,
        NONSANITY_LOCATION_KEY: SWIM_TRUNKS,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Gift Shop - Swim Bird Plushie": {
        LOCATION_ID_KEY: all_areas[GIFT_SHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3,
        LOCATION_ROOM_KEY: GIFT_SHOP,
        NONSANITY_LOCATION_KEY: SWIM_BIRD_PLUSHIE,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Gift Shop - Blue Tents": {
        LOCATION_ID_KEY: all_areas[GIFT_SHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4,
        LOCATION_ROOM_KEY: GIFT_SHOP,
        LOCATION_RULE_SIMPLE_COMMON: CanReachAllLocations(*list(trophies)),
        NONSANITY_LOCATION_KEY: BLUE_TENTS,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_trophy_sanity,
    },
    "Gift Shop - Cursed Coffers": {
        LOCATION_ID_KEY: all_areas[GIFT_SHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5,
        LOCATION_ROOM_KEY: GIFT_SHOP,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(SHRINE) | (Has(THE_CURSE_OF_BLACK_BRIDGE) & CanReachRegion(LIBRARY)),
        NONSANITY_LOCATION_KEY: CURSED_COFFERS,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    }
}

bookshop_items = {
    "Bookshop - The History of Orindia (1st ed.)": {
        LOCATION_ID_KEY: all_areas[BOOKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: BOOKSHOP,
        NONSANITY_LOCATION_KEY: HISTORY_OF_ORINDIA_1ST_ED,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        LOCATION_RULE_SIMPLE_COMMON: HasCoins(f"{BOOKSHOP} - The History of Orindia (1st ed.)"),
        LOCATION_SHOP_COST: {f"{BOOKSHOP} - The History of Orindia (1st ed.)": 20}
    },
    "Bookshop - A New Clue": {
        LOCATION_ID_KEY: all_areas[BOOKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: BOOKSHOP,
        NONSANITY_LOCATION_KEY: A_NEW_CLUE,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    "Bookshop - The Curse of Black Bridge": {
        LOCATION_ID_KEY: all_areas[BOOKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: BOOKSHOP,
        NONSANITY_LOCATION_KEY: THE_CURSE_OF_BLACK_BRIDGE,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    "Bookshop - Realm & Rune": {
        LOCATION_ID_KEY: all_areas[BOOKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3,
        LOCATION_ROOM_KEY: BOOKSHOP,
        NONSANITY_LOCATION_KEY: REALM_AND_RUNE,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    "Bookshop - Drafting Strategy: Architectural Digest Vol. 4": {
        LOCATION_ID_KEY: all_areas[BOOKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4,
        LOCATION_ROOM_KEY: BOOKSHOP,
        NONSANITY_LOCATION_KEY: DRAFTING_STRATEGY_ARCHITECTURAL_DIGEST_VOL_4,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    "Bookshop - Drafting Strategy: Architectural Digest Vol. 5": {
        LOCATION_ID_KEY: all_areas[BOOKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5,
        LOCATION_ROOM_KEY: BOOKSHOP,
        NONSANITY_LOCATION_KEY: DRAFTING_STRATEGY_ARCHITECTURAL_DIGEST_VOL_5,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
}

shop_items = gift_shop_items | bookshop_items

# I ignored Cloister upgrades for now, but they should probably be checked eventually, since some of them would be a break in logic for item pickups

standard_item_pickup = {
    "First Pickup - BATTERY PACK": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: BATTERY_PACK,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ATTIC,
                    ARCHIVES,
                    LABORATORY,
                    MAIL_ROOM,
                    PATIO,
                    STOREROOM,
                    WINE_CELLAR,
                    WORKSHOP,
                    CLOCK_TOWER,
                    TOOLSHED,
                    HOVEL,
                ]], 
                MechanariumDoorRule(3)
            ), 
            rare_children=Or(
                *[CanReachItemLocation(item) for item in [
                    SPARE_ROOM,
                    GARAGE,
                    UTILITY_CLOSET,
                    KITCHEN,
                ]]
            ),
            complex_children=Or(
                DarkRoomRule(),
                CarTrunkRule()
            ),
            extreme_children=Or(
                AdvancedExperimentRule(),
                TradingPostRule(BATTERY_PACK),
                UpgradedRoomRule(PATIO, SPARE_PATIO)
            )),
        
    },
    "First Pickup - BROKEN LEVER": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: BROKEN_LEVER,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    AQUARIUM,
                    ATTIC,
                    CLOISTER,
                    DRAFTING_STUDIO,
                    LABORATORY,
                    LOCKER_ROOM,
                    OBSERVATORY,
                    PATIO,
                    SAUNA,
                    SECURITY,
                    STOREROOM,
                    WEIGHT_ROOM,
                    WINE_CELLAR,
                    WORKSHOP,
                    SECRET_GARDEN,
                    CONSERVATORY,
                ]]
            ), 
            rare_children=Or(
                *[CanReachRegion(region) for region in [
                    SPARE_ROOM,
                    BILLIARD_ROOM,
                    GARAGE,
                    UTILITY_CLOSET,
                    KITCHEN,
                ]],
                DigSpotRule()
            ),
            other_children= DarkRoomRule() | AdvancedExperimentRule() | UpgradedRoomRule(SPARE_ROOM, SPARE_GREENROOM) | And(ShelteredRule(), CanReachRegion(FURNACE))
        ),
    },
    "First Pickup - COIN PURSE": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: COIN_PURSE,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    CLOSET,
                    WALK_IN_CLOSET,
                    PARLOR,
                    ATTIC,
                    WORKSHOP,
                    DINING_ROOM,
                    BEDROOM,
                    # MAIL_ROOM, # Packages # Freight Shipping would be problematic
                ]]
            ),
            rare_children=Or(
                *[CanReachRegion(region) for region in [
                    GALLERY,
                    BALLROOM,
                    DRAWING_ROOM,
                ]]
            ),
            other_children= LavatoryRule() | AdvancedExperimentRule() | UpgradedRoomRule(SPARE_ROOM, HER_LADYSHIPS_SPARE_ROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_MASTER_BEDROOM)
        ),
        
    },
    "First Pickup - COMPASS": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: COMPASS,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    AQUARIUM,
                    ATTIC,
                    CLOISTER,
                    CLOSET,
                    DRAFTING_STUDIO,
                    OBSERVATORY,
                    TERRACE,
                    WALK_IN_CLOSET,
                    WORKSHOP,
                    THRONE_ROOM,
                    # MAIL_ROOM, # Packages # Freight Shipping would be problematic
                ]]
            ),
            rare_children=Or(
                CanReachRegion(DEN), 
                CanReachRegion(TROPHY_ROOM, options=[OptionFilter(TrophySanity, True)])
            ),
            other_children= TrunkRule() | AdvancedExperimentRule() | CommissaryRule(COMPASS) |
                UpgradedRoomRule(SPARE_ROOM, HER_LADYSHIPS_SPARE_ROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_MASTER_BEDROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_TERRACE)
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {COMPASS}": 6}
        
    },
    "First Pickup - COUPON BOOK": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 6, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ATTIC,
                    CONFERENCE_ROOM,
                    DINING_ROOM,
                    LIBRARY,
                    MAIL_ROOM,
                    NOOK,
                    OFFICE,
                    VAULT,
                    WALK_IN_CLOSET,
                    MORNING_ROOM,
                    # MAIL_ROOM, # Packages # Freight Shipping would be problematic, but was redundant anyway
                ]]
            ),
            rare_children=Or(
                CanReachRegion(DEN), 
                CanReachRegion(PANTRY)
            ),
            other_children= AdvancedExperimentRule()
        ),
        
    },
    "First Pickup - GEAR WRENCH": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 7, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: GEAR_WRENCH,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachRegion(TOOLSHED), CanReachRegion(LOST_AND_FOUND),
        ) | AdvancedExperimentRule() | SpiralOfStarsRule(),
        
    },
    "First Pickup - HALL PASS": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 8, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: HALL_PASS,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                CLASSROOM_1,
                CLASSROOM_2,
                CLASSROOM_3,
                CLASSROOM_4,
                CLASSROOM_5,
                CLASSROOM_6,
                CLASSROOM_7,
                CLASSROOM_8,
                CLASSROOM_EXAM,
                DORMITORY,
                LOST_AND_FOUND,
            ]]
        ) | AdvancedExperimentRule() | SpiralOfStarsRule(),
        
    },
    "First Pickup - LOCK PICK KIT": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 9, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: LOCK_PICK_KIT,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ARCHIVES,
                    ATTIC,
                    RUMPUS_ROOM,
                    SECURITY,
                    VAULT,
                    WALK_IN_CLOSET,
                    WINE_CELLAR,
                    WORKSHOP,
                    CLOSED_EXHIBIT,
                    LOCKSMITH,
                    MAIL_ROOM, # Packages
                ]]
            ),
            rare_children=CanReachRegion(GARAGE),
            other_children= TrunkRule() | CarTrunkRule() | DarkRoomRule() | And(ShelteredRule(), CanReachRegion(FURNACE)) |
                AdvancedExperimentRule() | UpgradedRoomRule(SPARE_ROOM, "Servant's Spare Quarters") | UpgradedRoomRule(SPARE_ROOM, HER_LADYSHIPS_SPARE_ROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_MASTER_BEDROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_BEDROOM)
        ),
        
    },
    "First Pickup - LUCKY RABBIT'S FOOT": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 10, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: LUCKY_RABBITS_FOOT,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    CLOSET,
                    WALK_IN_CLOSET,
                    RUMPUS_ROOM,
                    NURSERY,
                    MORNING_ROOM,
                    THRONE_ROOM,
                    LOST_AND_FOUND,
                ]]
            ),
            rare_children=Or(
                CanReachRegion(GALLERY), 
                CanReachRegion(DEN), 
                CanReachRegion(BALLROOM)
            ),
            other_children= LavatoryRule() | AdvancedExperimentRule() | UpgradedRoomRule(SPARE_ROOM, HER_LADYSHIPS_SPARE_ROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_BEDROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_SERVANTS_QUARTERS)
        ),
        
    },
    "First Pickup - MAGNIFYING GLASS": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 11, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: MAGNIFYING_GLASS,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ARCHIVES,
                    ATTIC,
                    BOUDOIR,
                    CHAPEL,
                    COURTYARD,
                    DRAFTING_STUDIO,
                    GUEST_BEDROOM,
                    HER_LADYSHIPS_CHAMBER,
                    LABORATORY,
                    LIBRARY,
                    MAIL_ROOM,
                    NOOK,
                    OBSERVATORY,
                    OFFICE,
                    PARLOR,
                    STUDY,
                    WORKSHOP,
                    CLASSROOM_1,
                    CLASSROOM_2,
                    CLASSROOM_3,
                    CLASSROOM_4,
                    CLASSROOM_5,
                    CLASSROOM_6,
                    CLASSROOM_7,
                    CLASSROOM_8,
                    CLASSROOM_EXAM,
                    CONSERVATORY,
                ]]
            ),
            rare_children=Or(
                CanReachRegion(DEN), 
                CanReachRegion(DRAWING_ROOM),
            ),
            other_children= CarTrunkRule() | AdvancedExperimentRule() | CommissaryRule(MAGNIFYING_GLASS) | UpgradedRoomRule(SPARE_ROOM, SPARE_FOYER)
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {MAGNIFYING_GLASS}": 4}
    },
    "First Pickup - METAL DETECTOR": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 12, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: METAL_DETECTOR,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ARCHIVES,
                    ATTIC,
                    CLOSET,
                    COURTYARD,
                    GREENHOUSE,
                    MAIDS_CHAMBER,
                    MAIL_ROOM,
                    PATIO,
                    VERANDA,
                    WORKSHOP,
                    SECRET_GARDEN,
                    CLOCK_TOWER,
                    TOOLSHED,
                ]]
            ),
            rare_children=Or(
                CanReachRegion(GARAGE), 
                CanReachRegion(BOILER_ROOM)
            ),
            other_children= AdvancedExperimentRule() | CommissaryRule(METAL_DETECTOR) | UpgradedRoomRule(SPARE_ROOM, SPARE_PATIO) | UpgradedRoomRule(SPARE_ROOM, SPARE_VERANDA)
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {METAL_DETECTOR}": 10}
    },
    "First Pickup - REPELLENT": {
        LOCATION_ID_KEY: all_areas[LOST_AND_FOUND][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: LOST_AND_FOUND,
        LOCATION_ITEM_KEY: REPELLENT,
        
    },
    "First Pickup - RUNNING SHOES": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 14, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: RUNNING_SHOES,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    CLOSET,
                    GYMNASIUM,
                    LOCKER_ROOM,
                    RUMPUS_ROOM,
                    SAUNA,
                    THE_POOL,
                    WALK_IN_CLOSET,
                    WEIGHT_ROOM,
                    DORMITORY,
                    LOCKER_ROOM,
                ]]
            ),
            rare_children=CanReachRegion(GARAGE),
            other_children= AdvancedExperimentRule() | CommissaryRule(RUNNING_SHOES) | UpgradedRoomRule(MAIL_ROOM, FREIGHT_MAIL) | UpgradedRoomRule(SPARE_ROOM, SPARE_SERVANTS_QUARTERS)
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {RUNNING_SHOES}": 8}
    },
    "First Pickup - SALT SHAKER": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 15, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: SALT_SHAKER,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    RUMPUS_ROOM,
                    WALK_IN_CLOSET,
                    BILLIARD_ROOM,
                    DINING_ROOM,
                    MORNING_ROOM,
                ]]
            ),
            rare_children=Or(
                CanReachRegion(PANTRY), 
                CanReachRegion(KITCHEN)
            ),
            other_children= AdvancedExperimentRule() | CommissaryRule(SALT_SHAKER) |TradingPostRule(SALT_SHAKER) | SpiralOfStarsRule()
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {SALT_SHAKER}": 5}
    },
    "First Pickup - SHOVEL": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 16, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: SHOVEL,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    AQUARIUM,
                    ATTIC,
                    CLOISTER,
                    CLOSET,
                    COURTYARD,
                    GREENHOUSE,
                    PATIO,
                    STOREROOM,
                    TERRACE,
                    VERANDA,
                    WINE_CELLAR,
                    WORKSHOP,
                    SECRET_GARDEN,
                    CLOCK_TOWER,
                    SOLARIUM,
                    TUNNEL,
                    TOOLSHED,
                    HOVEL,
                ]]
            ),
            rare_children=Or(
                *[CanReachRegion(region) for region in [
                    SPARE_ROOM,
                    GARAGE,
                    UTILITY_CLOSET,
                    BOILER_ROOM,
                ]],
                CanReachRegion(TROPHY_ROOM, options=[OptionFilter(TrophySanity, True)]),
            ),
            other_children= TradingPostRule(SHOVEL) | SpiralOfStarsRule() | And(ShelteredRule(), CanReachRegion(FURNACE)) | CommissaryRule(SHOVEL) | # Also from AdvancedExperimentRule, but that requires SHOVEL
            UpgradedRoomRule(MAIL_ROOM, FREIGHT_MAIL) | UpgradedRoomRule(SPARE_ROOM, SPARE_GREENROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_PATIO) | UpgradedRoomRule(SPARE_ROOM, SPARE_VERANDA) | UpgradedRoomRule(SPARE_ROOM, SPARE_TERRACE)
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {SHOVEL}": 6}
    },
    "First Pickup - SLEDGE HAMMER": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 17, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: SLEDGE_HAMMER,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ATTIC,
                    CLOSET,
                    COURTYARD,
                    GREENHOUSE,
                    STOREROOM,
                    VERANDA,
                    WORKSHOP,
                    WINE_CELLAR,
                    SECRET_GARDEN,
                    TUNNEL,
                    TOOLSHED,
                ]]
            ),
            rare_children=Or(
                *[CanReachRegion(region) for region in [
                    SPARE_ROOM,
                    GARAGE,
                    MUSIC_ROOM,
                    UTILITY_CLOSET,
                ]],
                CanReachRegion(TROPHY_ROOM, options=[OptionFilter(TrophySanity, True)])
            ),
            other_children= AdvancedExperimentRule() | TradingPostRule(SLEDGE_HAMMER) | SpiralOfStarsRule() | And(ShelteredRule(), CanReachRegion(FURNACE)) | CommissaryRule(SLEDGE_HAMMER) |
                UpgradedRoomRule(MAIL_ROOM, FREIGHT_MAIL) | UpgradedRoomRule(SPARE_ROOM, SPARE_FOYER) | UpgradedRoomRule(SPARE_ROOM, "Spare Hall")
        ),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {SLEDGE_HAMMER}": 8}
    },
    "First Pickup - SLEEPING MASK": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 18, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: SLEEPING_MASK,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                BEDROOM,
                BOUDOIR,
                CLOSET,
                MASTER_BEDROOM,
                SAUNA,
                WALK_IN_CLOSET,
                # MAIL_ROOM, # Packages # Freight Shipping would be problematic
            ]]
        ) | AdvancedExperimentRule() | SpiralOfStarsRule() | CommissaryRule(SLEEPING_MASK) |
        UpgradedRoomRule(SPARE_ROOM, HER_LADYSHIPS_SPARE_ROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_BEDROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_MASTER_BEDROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_SERVANTS_QUARTERS),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - {SLEEPING_MASK}": 8}
    },
    "First Pickup - STOPWATCH": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 19, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: STOPWATCH,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                CanReachRegion(CLOCK_TOWER), 
                CanReachRegion(LOST_AND_FOUND)
            ),
            rare_children=And(
                CanReachItemLocation(JACK_HAMMER), 
                DigSpotRule()
            )
        ),
        
    },
    "First Pickup - TELESCOPE": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 20, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: TELESCOPE,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                HER_LADYSHIPS_CHAMBER,
                WALK_IN_CLOSET,
            ]]
        ) | AdvancedExperimentRule() | SpiralOfStarsRule() | 
        UpgradedRoomRule(SPARE_ROOM, HER_LADYSHIPS_SPARE_ROOM),
        
    },
    "First Pickup - TREASURE MAP": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 21, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: TREASURE_MAP,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    ATTIC,
                    DRAFTING_STUDIO,
                    LIBRARY,
                    MAIL_ROOM,
                    OBSERVATORY,
                    RUMPUS_ROOM,
                    STUDY,
                    WINE_CELLAR,
                    CLOCK_TOWER,
                    LOCKER_ROOM,
                ]]
            ),
            rare_children=Or(
                CanReachRegion(DEN), 
                CanReachRegion(TROPHY_ROOM, options=[OptionFilter(TrophySanity, True)])
            ),
            other_children= TrunkRule() | CarTrunkRule() | LavatoryRule() |
                UpgradedRoomRule(SPARE_ROOM, SPARE_FOYER) | UpgradedRoomRule(SPARE_ROOM, "Spare Secret Passage")
        ),
        
    },
    "First Pickup - WATERING CAN": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 22, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: WATERING_CAN,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachRegion(GREENHOUSE), CanReachRegion(TOOLSHED), CanReachRegion(HOVEL), CanReachRegion(LOST_AND_FOUND)
        ) | AdvancedExperimentRule() | SpiralOfStarsRule() |
        UpgradedRoomRule(SPARE_ROOM, SPARE_GREENROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_PATIO) | UpgradedRoomRule(SPARE_ROOM, SPARE_VERANDA) | UpgradedRoomRule(SPARE_ROOM, SPARE_TERRACE),
        
    },
}

special_key_pickup = {
    "First Pickup - BASEMENT KEY": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 30, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: BASEMENT_KEY,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(ANTECHAMBER) | SpiralOfStarsRule(),
        MIN_GOAL: ROOM46_GOAL,
    },
    "First Pickup - CAR KEYS": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 31, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: CAR_KEYS,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                *[CanReachRegion(region) for region in [
                    BEDROOM,
                    BILLIARD_ROOM,
                    DINING_ROOM,
                    GYMNASIUM,
                    LOCKER_ROOM,
                    MUSIC_ROOM,
                    OFFICE,
                    PARLOR,
                    PATIO,
                    RUMPUS_ROOM,
                    SAUNA,
                    SECURITY,
                    THE_POOL,
                    WALK_IN_CLOSET,
                    LOCKER_ROOM,
            ]]),
            rare_children=Or(
                CanReachRegion(GALLERY), 
                CanReachRegion(DEN), 
                CanReachRegion(LOCKSMITH),
            ),
            other_children= TrunkRule() | AdvancedExperimentRule() | SpiralOfStarsRule() | 
                UpgradedRoomRule(SPARE_ROOM, SPARE_BEDROOM) | UpgradedRoomRule(SPARE_ROOM, SPARE_PATIO) | UpgradedRoomRule(SPARE_ROOM, SPARE_SERVANTS_QUARTERS)
        ),
        
    },
    "First Pickup - KEY 8": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 32, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: KEY_8,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            CanReachRegion(GALLERY), 
            extreme_children=CanReachRegion(LOST_AND_FOUND), # Lost & Found: Day 365+, Extreme Filter Only
        ),
        
    },
    "First Pickup - KEYCARD": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 33, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: KEYCARD,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                ARCHIVES,
                CLOSET,
                CONFERENCE_ROOM,
                GUEST_BEDROOM,
                MAIL_ROOM,
                MUSIC_ROOM,
                LABORATORY,
                LOCKER_ROOM,
                OFFICE,
                RUMPUS_ROOM,
                SAUNA,
                SECURITY,
                STUDY,
                THE_POOL,
                VAULT,
                WALK_IN_CLOSET,
                DORMITORY,
                LOCKER_ROOM,
            ]]
        ) | CarTrunkRule() | DarkRoomRule() | TrunkRule() | AdvancedExperimentRule(),
        
    },
    "First Pickup - PRISM KEY_0": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 34, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: PRISM_KEY_0,
        LOCATION_RULE_SIMPLE_COMMON: SeenRule(
            Or(
                CanReachRegion(MUSIC_ROOM), CanReachRegion(LOST_AND_FOUND), CanReachRegion(LOCKSMITH)
            ),
            complex_children=And(
                CanReachRegion(FREEZER),
                Or(CanReachItemLocation(BURNING_GLASS), CanReachItemLocation(TORCH)),
            ),
            other_children=PlanetariumRule()
        ),
        
    },
    "First Pickup - SECRET GARDEN KEY": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 35, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: SECRET_GARDEN_KEY,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachRegion(ATTIC), CanReachRegion(MUSIC_ROOM), CanReachRegion(LOST_AND_FOUND), CanReachRegion(LOCKSMITH), CanReachRegion(BILLIARD_ROOM)
        ) | DigSpotRule() | CarTrunkRule() | TrunkRule(),
        
    },
    "First Pickup - SILVER KEY": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 36, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        LOCATION_ITEM_KEY: SILVER_KEY,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                CLOSET,
                MUSIC_ROOM,
                HER_LADYSHIPS_CHAMBER,
                LOCKSMITH,
                BILLIARD_ROOM, # Dartboard puzzle
                # MAIL_ROOM, # Packages # Freight Shipping would be problematic
            ]]
        ) | MechanariumDoorRule(2) | DigSpotRule() | 
        And(
            CanReachRegion(FREEZER),
            Or(CanReachItemLocation(BURNING_GLASS), CanReachItemLocation(TORCH)),
            CanReachItemLocation(PRISM_KEY_0),
            options=complex_logic_filter
        ) | TrunkRule() | AdvancedExperimentRule() | SpiralOfStarsRule(),
        
    },
    # Not included since it is only used in the room it spawn in in both cases
    # "First Pickup - Wind-up Key": {
    #     LOCATION_ID_KEY: get_room_location_id("Campsite", 37), # Doesn't spawn there, but putting it there and adding spawn locations as requirements
    #     LOCATION_ROOM_KEY: "Campsite",
    #     LOCATION_ITEM_KEY: "Wind-up Key",
    #     LOCATION_RULE: lambda state, world: obf_can_reach_region("Parlor", state, world) 
    #     or state.can_reach_region("Observatory", world.player) # Spiral of Stars
    #     or can_reach_item_location("Jack Hammer", state, world.player)
    #     or state.can_reach_region("Tunnel Area Past Blue Door", world.player) # I would be very surprised if this is the only one a player has access to, but adding just in case
    # }
}

showroom_item_pickup = {
    "First Pickup - CHRONOGRAPH": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 40, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        # LOCATION_ITEM_KEY: "CHRONOGRAPH",
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("CHRONOGRAPH") | SpiralOfStarsRule(),
        LOCATION_SHOP_COST: {f"{SHOWROOM} - CHRONOGRAPH": 30}
    },
    "First Pickup - EMERALD BRACELET": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 41, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        # LOCATION_ITEM_KEY: "EMERALD BRACELET",
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("EMERALD BRACELET") | SpiralOfStarsRule(),
        LOCATION_SHOP_COST: {f"{SHOWROOM} - EMERALD BRACELET": 60}
    },
    "First Pickup - MASTER KEY": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 42, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        # LOCATION_ITEM_KEY: "MASTER KEY",
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("MASTER KEY") | SpiralOfStarsRule(),
        LOCATION_SHOP_COST: {f"{SHOWROOM} - MASTER KEY": 80}
    },
    "First Pickup - MOON PENDANT": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 43, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        # LOCATION_ITEM_KEY: "MOON PENDANT",
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("MOON PENDANT") | SpiralOfStarsRule(),
        LOCATION_SHOP_COST: {f"{SHOWROOM} - MOON PENDANT": 20}
    },
    "First Pickup - ORNATE COMPASS": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 44, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        # LOCATION_ITEM_KEY: "ORNATE COMPASS",
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("ORNATE COMPASS") | SpiralOfStarsRule(),
        LOCATION_SHOP_COST: {f"{SHOWROOM} - ORNATE COMPASS": 50}
    },
    "First Pickup - SILVER SPOON": {
        LOCATION_ID_KEY: all_areas[CAMPSITE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 45, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: CAMPSITE,
        # LOCATION_ITEM_KEY: "SILVER SPOON",
        LOCATION_RULE_SIMPLE_COMMON: ShowroomRule("SILVER SPOON") | SpiralOfStarsRule(),
        LOCATION_SHOP_COST: {f"{SHOWROOM} - SILVER SPOON": 30}
    },
}

unique_item_pickup = {
    "First Pickup - CROWN": {
        LOCATION_ID_KEY: all_areas[ROOM_46][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 6,
        LOCATION_ROOM_KEY: ROOM_46,
        LOCATION_ITEM_KEY: CROWN,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - CURSED EFFIGY": {
        LOCATION_ID_KEY: all_areas[SHRINE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SHRINE,
        LOCATION_ITEM_KEY: CURSED_EFFIGY,
        LOCATION_RULE_SIMPLE_COMMON: And(
            Or(
                CanReachItemLocation(SLEDGE_HAMMER), CanReachItemLocation(MORNING_STAR)
            ),
            CanReachRegion(GIFT_SHOP) # Remove this dependency one gift shop items are implemented
        ),
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - DIARY KEY": {
        LOCATION_ID_KEY: all_areas[TOMB][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 101,
        LOCATION_ROOM_KEY: TOMB,
        LOCATION_ITEM_KEY: DIARY_KEY,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS), 
            CanReachItemLocation(TORCH)
        ),
    },
    "First Pickup - KEY of Aries": {
        LOCATION_ID_KEY: all_areas[ARIES_COURT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ARIES_COURT,
        LOCATION_ITEM_KEY: KEY_OF_ARIES,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(OBSERVATORY),
        MIN_GOAL: ASCEND_GOAL,
    },
    "First Pickup - LUNCH BOX": {
        LOCATION_ID_KEY: all_areas[DINING_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: DINING_ROOM,
        LOCATION_ITEM_KEY: LUNCH_BOX,
        LOCATION_RULE_SIMPLE_COMMON: And(CanReachRegion(GIFT_SHOP), HasCoins(f"{GIFT_SHOP} - {LUNCH_BOX}")),
        # Remove gift shop dependency once gift shop items are implemented
        LOCATION_SHOP_COST: {f"{GIFT_SHOP} - {LUNCH_BOX}": 15},
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - MICROCHIP 1": {
        LOCATION_ID_KEY: all_areas[WEST_PATH][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: WEST_PATH,
        LOCATION_ITEM_KEY: MICROCHIP_1,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(SHOVEL),
        
    },
    "First Pickup - MICROCHIP 2": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 10,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_ITEM_KEY: MICROCHIP_2,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(SLEDGE_HAMMER), CanReachItemLocation(MORNING_STAR)
        ),
        
    },
    "First Pickup - MICROCHIP 3": {
        LOCATION_ID_KEY: all_areas[BLACKBRIDGE_GROTTO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: BLACKBRIDGE_GROTTO,
        LOCATION_ITEM_KEY: MICROCHIP_3,
        
    },
    "First Pickup - PAPER CROWN": {
        LOCATION_ID_KEY: all_areas[CLOSED_EXHIBIT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: CLOSED_EXHIBIT,
        LOCATION_ITEM_KEY: PAPER_CROWN,
        # TODO: Require at least 2 Ls or alternatives for back access
        
    },
    "First Pickup - ROYAL SCEPTER": {
        LOCATION_ID_KEY: all_areas[TREASURE_TROVE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TREASURE_TROVE,
        LOCATION_ITEM_KEY: ROYAL_SCEPTER,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachRegion(SHRINE), CanReachItemLocation(KEY_OF_ARIES),
            Or(
                And( # Grounds to Precipice Elevator
                    CanReachRegion(APPLE_ORCHARD),
                    CanReachRegion(SCHOOLHOUSE),
                    CanReachRegion(HOVEL),
                    CanReachRegion(GEMSTONE_CAVERN)
                ),
                CanReachItemLocation("Moon Pendant"),
                CanReachRegion(COAT_CHECK)
            )
        ),
        MIN_GOAL: ASCEND_GOAL,
    }
}

item_pickups = standard_item_pickup | special_key_pickup | showroom_item_pickup | unique_item_pickup

workshop_contraptions = {
    "First Pickup - Burning Glass": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: BURNING_GLASS,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(MAGNIFYING_GLASS), CanReachItemLocation(METAL_DETECTOR)
        ),
        
    },
    "First Pickup - Detector Shovel": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: DETECTOR_SHOVEL,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(SHOVEL), CanReachItemLocation(METAL_DETECTOR)
        ),
        
    },
    "First Pickup - Dowsing Rod": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: DOWSING_ROD,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(SHOVEL), CanReachItemLocation(COMPASS)
        ),
        
    },
    "First Pickup - Power Hammer": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: POWER_HAMMER,
        LOCATION_RULE_SIMPLE_COMMON: ComboItemRule(SLEDGE_HAMMER, BROKEN_LEVER, BATTERY_PACK),
    },
    "First Pickup - Electromagnet": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: ELECTROMAGNET,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(COMPASS), CanReachItemLocation(BATTERY_PACK)
        ),
        
    },
    "First Pickup - Lucky Purse": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 6,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: LUCKY_PURSE,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(COIN_PURSE), CanReachItemLocation(LUCKY_RABBITS_FOOT)
        ),
        
    },
    "First Pickup - Jack Hammer": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 7,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: JACK_HAMMER,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(SHOVEL), CanReachItemLocation(BATTERY_PACK), CanReachItemLocation(BROKEN_LEVER)
        ),
        
    },
    "First Pickup - Pick Sound Amplifier": {
        LOCATION_ID_KEY: all_areas[WORKSHOP][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 8,
        LOCATION_ROOM_KEY: WORKSHOP,
        LOCATION_ITEM_KEY: PICK_SOUND_AMPLIFIER,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(LOCK_PICK_KIT), CanReachItemLocation(METAL_DETECTOR)
        ),
        
    },
}

upgrade_disks = {
    "Upgrade Disk - Office": {
        LOCATION_ID_KEY: all_areas[OFFICE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: OFFICE,
        LOCATION_ITEM_KEY: UPGRADE_DISK_OFFICE,
    },
    "Upgrade Disk - Morning Room": {
        LOCATION_ID_KEY: all_areas[MORNING_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: MORNING_ROOM,
        LOCATION_ITEM_KEY: UPGRADE_DISK_MORNING_ROOM,
    },
    "Upgrade Disk - Her Ladyship's Chamber": {
        LOCATION_ID_KEY: all_areas[HER_LADYSHIPS_CHAMBER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: HER_LADYSHIPS_CHAMBER,
        LOCATION_ITEM_KEY: UPGRADE_DISK_HER_LADYSHIPS_CHAMBER,
    },
    "Upgrade Disk - Commissary": {
        LOCATION_ID_KEY: all_areas[COMMISSARY][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: COMMISSARY,
        LOCATION_ITEM_KEY: UPGRADE_DISK_COMMISSARY,
        LOCATION_RULE_SIMPLE_COMMON: CommissaryRule("Upgrade Disk"),
        LOCATION_SHOP_COST: {f"{COMMISSARY} - Upgrade Disk": 15}
    },
    "Upgrade Disk - Garage": {
        LOCATION_ID_KEY: all_areas[GARAGE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: GARAGE,
        LOCATION_ITEM_KEY: UPGRADE_DISK_GARAGE,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(CAR_KEYS),
    },
    "Upgrade Disk - Great Hall": {
        LOCATION_ID_KEY: all_areas[GREAT_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: GREAT_HALL,
        LOCATION_ITEM_KEY: UPGRADE_DISK_GREAT_HALL,
    },
    "Upgrade Disk - Vault": {
        LOCATION_ID_KEY: all_areas[VAULT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: VAULT,
        LOCATION_ITEM_KEY: UPGRADE_DISK_VAULT,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(VAULT_KEY_304),
    },
    "Upgrade Disk - Trading Post Dynamite": {
        LOCATION_ID_KEY: all_areas[TRADING_POST][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: TRADING_POST,
        LOCATION_ITEM_KEY: UPGRADE_DISK_TRADING_POST_DYNAMITE,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS), CanReachItemLocation(TORCH)
        ),
    },
    "Upgrade Disk - Freezer": {
        LOCATION_ID_KEY: all_areas[FREEZER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: FREEZER,
        LOCATION_ITEM_KEY: UPGRADE_DISK_FREEZER,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS), CanReachItemLocation(TORCH), CanReachItemLocation(POWER_HAMMER), CanReachRegion(FURNACE)
        )
    },
    "Upgrade Disk - Tomb": {
        LOCATION_ID_KEY: all_areas[TOMB][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: TOMB,
        LOCATION_ITEM_KEY: UPGRADE_DISK_TOMB,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS),
            CanReachItemLocation(TORCH)
        ),
    },
    "Upgrade Disk - The Foundation": {
        LOCATION_ID_KEY: all_areas[FOUNDATION_ELEVATOR][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: FOUNDATION_ELEVATOR,
        LOCATION_ITEM_KEY: UPGRADE_DISK_FOUNDATION,
    },
    "Upgrade Disk - Abandoned Mine": {
        LOCATION_ID_KEY: all_areas[ABANDONED_MINE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ABANDONED_MINE,
        LOCATION_ITEM_KEY: UPGRADE_DISK_ABANDONED_MINE,
    },
    "Upgrade Disk - Lost & Found": {
        LOCATION_ID_KEY: all_areas[LOST_AND_FOUND][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: LOST_AND_FOUND,
        LOCATION_ITEM_KEY: UPGRADE_DISK_LOST_AND_FOUND,
    },
    "Upgrade Disk - Mechanarium": {
        LOCATION_ID_KEY: all_areas[MECHANARIUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: MECHANARIUM,
        LOCATION_ITEM_KEY: UPGRADE_DISK_MECHANARIUM,
        LOCATION_RULE_SIMPLE_COMMON: MechanariumDoorRule(3),
    },
    "Upgrade Disk - Archives": {
        LOCATION_ID_KEY: all_areas[ARCHIVES][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: ARCHIVES,
        LOCATION_ITEM_KEY: UPGRADE_DISK_ARCHIVES,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(CABINET_KEY_1),
    },
    "Upgrade Disk - Trading Post Trade": {
        LOCATION_ID_KEY: all_areas[TRADING_POST][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: TRADING_POST,
        LOCATION_ITEM_KEY: UPGRADE_DISK_TRADING_POST_TRADE,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            Or(*[
                CanReachItemLocation(x) for x in [
                    ORNATE_COMPASS,
                    EMERALD_BRACELET,
                    MASTER_KEY,
                ]
            ], options=[OptionFilter(SpecialShopSanity, True)]),
            Or(*[
                ShowroomRule(x) for x in [
                    ORNATE_COMPASS,
                    EMERALD_BRACELET,
                    MASTER_KEY,
                ]
            ], options=[OptionFilter(SpecialShopSanity, False)]),
            And(
                CanReachItemLocation(CURSED_EFFIGY),
                CanReachItemLocation("Moon Pendant"),
                CanReachRegion(COAT_CHECK),
                options=[OptionFilter(GoalType, GoalType.option_room46, operator="gt")]
            )
        )
    },
}

vault_keys = {
    "First Pickup - Vault Key 149": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_ITEM_KEY: VAULT_KEY_149,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                ATTIC,
                RUMPUS_ROOM,
                SECURITY,
                LOCKER_ROOM,
                MUSIC_ROOM,
            ]]
        ) | DigSpotRule() | Filtered(CanReachRegion(TROPHY_ROOM, options=rare_logic_filter), options=[OptionFilter(TrophySanity, True)]) | AdvancedExperimentRule(),
        
    },
    "First Pickup - Vault Key 233": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_ITEM_KEY: VAULT_KEY_233,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                OFFICE,
                SAUNA,
                WINE_CELLAR,
                MORNING_ROOM,
                LOCKER_ROOM,
                MUSIC_ROOM,
            ]]
        ) | DigSpotRule() | LavatoryRule() | AdvancedExperimentRule() | And(ShelteredRule(), CanReachRegion(FURNACE)),
        
    },
    "First Pickup - Vault Key 304": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 6, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_ITEM_KEY: VAULT_KEY_304,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            *[CanReachRegion(region) for region in [
                CONFERENCE_ROOM,
                HER_LADYSHIPS_CHAMBER,
                WALK_IN_CLOSET,
                HOVEL,
            ]
        ]) | DigSpotRule() | CanReachRegion(DRAWING_ROOM, options=rare_logic_filter) | UpgradedRoomRule(SPARE_ROOM, "Spare Hall"),
        
    },
    "First Pickup - Vault Key 370": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 7, # Doesn't spawn there, but putting it there and adding spawn locations as requirements
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_ITEM_KEY: VAULT_KEY_370,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(LOST_AND_FOUND) | DigSpotRule(),
        
    },
}

sanctum_keys = {
    "First Pickup - Sanctum Key - Room 46": {
        LOCATION_ID_KEY: all_areas[ROOM_46][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5,
        LOCATION_ROOM_KEY: ROOM_46,
        LOCATION_ITEM_KEY: SANCTUM_KEY_ANTECHAMBER,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Vault": {
        LOCATION_ID_KEY: all_areas[VAULT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: VAULT,
        LOCATION_ITEM_KEY: SANCTUM_KEY_VAULT,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(VAULT_KEY_370),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Clock Tower": {
        LOCATION_ID_KEY: all_areas[CLOCK_TOWER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: CLOCK_TOWER,
        LOCATION_ITEM_KEY: SANCTUM_KEY_CLOCK_TOWER,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Reservoir Bottom": {
        LOCATION_ID_KEY: all_areas[RESERVOIR_BOTTOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: RESERVOIR_BOTTOM,
        LOCATION_ITEM_KEY: SANCTUM_KEY_RESERVOIR,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Throne Room": {
        LOCATION_ID_KEY: all_areas[THRONE_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: THRONE_ROOM,
        LOCATION_ITEM_KEY: SANCTUM_KEY_THRONE_ROOM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Safehouse": {
        LOCATION_ID_KEY: all_areas[SAFEHOUSE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SAFEHOUSE,
        LOCATION_ITEM_KEY: SANCTUM_KEY_SAFEHOUSE,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Music Room": {
        LOCATION_ID_KEY: all_areas[MUSIC_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: MUSIC_ROOM,
        LOCATION_ITEM_KEY: SANCTUM_KEY_MUSIC_ROOM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "First Pickup - Sanctum Key - Mechanarium": {
        LOCATION_ID_KEY: all_areas[MECHANARIUM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: MECHANARIUM,
        LOCATION_ITEM_KEY: SANCTUM_KEY_MECHANARIUM,
        LOCATION_RULE_SIMPLE_COMMON: MechanariumDoorRule(4),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    }
}

file_cabinet_keys = {
    "First Pickup - File Cabinet Key - Patio": {
        LOCATION_ID_KEY: all_areas[PATIO][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: PATIO,
        LOCATION_ITEM_KEY: CABINET_KEY_1,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(SHOVEL),
        
    },
    "First Pickup - File Cabinet Key - Laundry Room": {
        LOCATION_ID_KEY: all_areas[LAUNDRY_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: LAUNDRY_ROOM,
        LOCATION_ITEM_KEY: CABINET_KEY_2,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(SHOVEL),
        
    },
    "First Pickup - File Cabinet Key - Tunnel Area Past Crates": {
        LOCATION_ID_KEY: all_areas[TUNNEL_AREA_PAST_CRATES][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: TUNNEL_AREA_PAST_CRATES,
        LOCATION_ITEM_KEY: CABINET_KEY_3,
        
    },
}

keys = vault_keys | sanctum_keys | file_cabinet_keys | special_key_pickup

shuffled_sanctum_solves = {
    f"Sanctum Solve - {SANCTUMS[i]}": {
        LOCATION_ID_KEY: all_areas[SANCTUMS[i]][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: SANCTUMS[i],
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled,
    }
    for i in range(len(SANCTUMS))
}

progressive_sanctum_solves = {
    f"Sanctum Solve - Sanctum {i + 1}": {
        LOCATION_ID_KEY: all_areas[f"Sanctum {i + 1}"][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: f"Sanctum {i + 1}",
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive,
    }
    for i in range(8)
}

doors_walls_and_gates = {
    "West Gate": {
        LOCATION_ID_KEY: all_areas[WEST_PATH][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: WEST_PATH,
        LOCATION_RULE_SIMPLE_COMMON: Has(WEST_GATE_PATH)
    },
    "Break Grounds to Sealed Entrance Wall": {
        LOCATION_ID_KEY: all_areas[SEALED_ENTRANCE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SEALED_ENTRANCE,
    },
    "Break Basement to Sealed Entrance Wall": {
        LOCATION_ID_KEY: all_areas[SEALED_ENTRANCE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: SEALED_ENTRANCE,
    },
    "Break Weight Room Wall": {
        LOCATION_ID_KEY: all_areas[WEIGHT_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: WEIGHT_ROOM,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(POWER_HAMMER)
    },
    "Break Greenhouse Wall": {
        LOCATION_ID_KEY: all_areas[GREENHOUSE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: GREENHOUSE,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(POWER_HAMMER)
    },
    "Break Secret Garden Wall": {
        LOCATION_ID_KEY: all_areas[SECRET_GARDEN][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SECRET_GARDEN,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(POWER_HAMMER)
    },
    "Break Freezer Wall": {
        LOCATION_ID_KEY: all_areas[FREEZER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: FREEZER,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(POWER_HAMMER),
            CanReachRegion(FURNACE),
            CanReachItemLocation(BURNING_GLASS),
            CanReachItemLocation(TORCH)
        ),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED, # Not sure if this gets hooked anywhere since its not persistent
    },
    "Break Precipice Wall": {
        LOCATION_ID_KEY: all_areas[THE_PRECIPICE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: THE_PRECIPICE,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(POWER_HAMMER),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED, # Not currently hooked on the mod side
    },
    "Break Tunnel Wall": {
        LOCATION_ID_KEY: all_areas[TUNNEL_AREA_PAST_SEALED_DOOR][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TUNNEL_AREA_PAST_SEALED_DOOR,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(POWER_HAMMER),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED, # Not currently hooked on the mod side
        MIN_GOAL: ROOM46_GOAL,
    },
    "Unlock Basement Door The Foundation": {
        LOCATION_ID_KEY: all_areas[THE_FOUNDATION][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: THE_FOUNDATION,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(BASEMENT_KEY),
        MIN_GOAL: ROOM46_GOAL,
    },
    "Unlock Basement Door The Well": {
        LOCATION_ID_KEY: all_areas[THE_WELL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: THE_WELL,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(BASEMENT_KEY),
        MIN_GOAL: ROOM46_GOAL,
    },
    "Unlock Basement Door Tunnel Area": {
        LOCATION_ID_KEY: all_areas[TUNNEL_AREA_PAST_BASEMENT_KEY_DOOR][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: TUNNEL_AREA_PAST_BASEMENT_KEY_DOOR,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(BASEMENT_KEY),
        MIN_GOAL: ROOM46_GOAL,
    },
    "Solve Tomb Puzzle 1": {
        LOCATION_ID_KEY: all_areas[CATACOMBS][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: CATACOMBS,
    },
    "Solve Tomb Puzzle 2": {
        LOCATION_ID_KEY: all_areas[CATACOMBS][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: CATACOMBS,
    },
    "Open the Torch Chamber Shortcut": {
        LOCATION_ID_KEY: all_areas[TORCH_CHAMBER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: TORCH_CHAMBER,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS),
            CanReachItemLocation(TORCH)
        ),
    },
    "Open Deposit Box 053": {
        LOCATION_ID_KEY: all_areas[VAULT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: VAULT,
        LOCATION_RULE_SIMPLE_COMMON: CanReachItemLocation(KEY_8),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    "Open Basement to Reservoir Door": {
        LOCATION_ID_KEY: all_areas[BASEMENT][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: BASEMENT,
    },
    "Lower The Foundation Elevator": {
        LOCATION_ID_KEY: all_areas[THE_FOUNDATION][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: THE_FOUNDATION,
    },
}

misc_locations = {
    "Entrance Hall East Vase": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 8,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(SLEDGE_HAMMER),
            CanReachItemLocation(MORNING_STAR)
        )
    },
    "Entrance Hall West Vase": {
        LOCATION_ID_KEY: all_areas[ENTRANCE_HALL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 9,
        LOCATION_ROOM_KEY: ENTRANCE_HALL,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(SLEDGE_HAMMER),
            CanReachItemLocation(MORNING_STAR)
        )
    },
    CURSED_COFFERS: {
        LOCATION_ID_KEY: all_areas[SHRINE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: SHRINE,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(SLEDGE_HAMMER),
            CanReachItemLocation(MORNING_STAR)
        ),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED, # Needs a goal past 46 as you need to be able to buy coffers from Gift Shop
        MIN_GOAL: SANCTUMS_GOAL,
    },
    "Gasline Valve - Orchard": {
        LOCATION_ID_KEY: all_areas[APPLE_ORCHARD][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: APPLE_ORCHARD,
        LOCATION_RULE_SIMPLE_COMMON: Has(APPLE_ORCHARD),
    },
    "Gasline Valve - Schoolhouse": {
        LOCATION_ID_KEY: all_areas[SCHOOLHOUSE][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: SCHOOLHOUSE,
    },
    "Gasline Valve - Hovel": {
        LOCATION_ID_KEY: all_areas[HOVEL][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: HOVEL,
    },
    "Gasline Valve - Gemstone Cavern": {
        LOCATION_ID_KEY: all_areas[GEMSTONE_CAVERN][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: GEMSTONE_CAVERN,
    },
    "Scorch Sundial": {
        LOCATION_ID_KEY: all_areas[APPLE_ORCHARD][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: APPLE_ORCHARD,
        LOCATION_RULE_SIMPLE_COMMON: Or(
            CanReachItemLocation(BURNING_GLASS),
            CanReachItemLocation(TORCH)
        ),
    },
    "Raise Satellite": {
        LOCATION_ID_KEY: all_areas[APPLE_ORCHARD][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: APPLE_ORCHARD,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachLocation("Scorch Sundial"),
            CanReachItemLocation(MICROCHIP_1),
            CanReachItemLocation(MICROCHIP_2),
            CanReachItemLocation(MICROCHIP_3),
        ),
    },
    "VAC Controls": {
        LOCATION_ID_KEY: all_areas[UTILITY_CLOSET][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: UTILITY_CLOSET,
    },
    "Allowance Token - Cloister Statue": {
        LOCATION_ID_KEY: all_areas[CLOISTER][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: CLOISTER,
    },
    "Allowance Token - Outer Entrance Hall Vase": {
        LOCATION_ID_KEY: all_areas[OUTER_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: OUTER_ROOM,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachRegion(SHRINE),
            Or(
                SledgeHammerNotFromToolshedRule(),
                And(
                    CanReachItemLocation(SLEDGE_HAMMER),
                    Or(
                        CanReachRegion(COAT_CHECK),
                        CanReachItemLocation(MOON_PENDANT)
                    )
                ),
                CanReachItemLocation(MORNING_STAR)
            )
        ),
    },
    "Allowance Tokens - Reservoir Bottom": {
        LOCATION_ID_KEY: all_areas[RESERVOIR_BOTTOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: RESERVOIR_BOTTOM,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    # Ignoring deposit box allowance tokens for now, since they are missable (don't respawn if not picked up)
    "Baron Bafflers": {
        LOCATION_ID_KEY: all_areas[BEDROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 100,
        LOCATION_ROOM_KEY: BEDROOM,
        LOCATION_RULE_SIMPLE_COMMON: And(
            CanReachItemLocation(SHOVEL),
            CanReachItemLocation(TREASURE_MAP)
        ),
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    "Laboratory Puzzle": {
        LOCATION_ID_KEY: all_areas[LABORATORY][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: LABORATORY,
        LOCATION_RULE_SIMPLE_COMMON: CanReachRegion(BOILER_ROOM),
    },
    "Alzara Fortune 1": {
        LOCATION_ID_KEY: all_areas[RUMPUS_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 1,
        LOCATION_ROOM_KEY: RUMPUS_ROOM,
    },
    "Alzara Fortune 2": {
        LOCATION_ID_KEY: all_areas[RUMPUS_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 2,
        LOCATION_ROOM_KEY: RUMPUS_ROOM,
    },
    "Alzara Fortune 3": {
        LOCATION_ID_KEY: all_areas[RUMPUS_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 3,
        LOCATION_ROOM_KEY: RUMPUS_ROOM,
    },
    "Alzara Fortune 4": {
        LOCATION_ID_KEY: all_areas[RUMPUS_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 4,
        LOCATION_ROOM_KEY: RUMPUS_ROOM,
    },
    "Alzara Fortune 5": {
        LOCATION_ID_KEY: all_areas[RUMPUS_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 5,
        LOCATION_ROOM_KEY: RUMPUS_ROOM,
    },
    "Alzara Fortune 6": {
        LOCATION_ID_KEY: all_areas[RUMPUS_ROOM][ROOM_ITEM_ID_KEY] * ROOM_MULTIPLIER + 6,
        LOCATION_ROOM_KEY: RUMPUS_ROOM,
    }
}

# TODO-1: add locations for other stuff later.
# Chapel Keeper

# Blueprint first pickup

# Treasure Map Chests? (Might need to pre-calculate min piece counts for chest locations)

# Mirror Room Floorplan Duplicates?

# Swansong/SwansongHSS + Blackbridge passwords

# Reservoir/Treasure Trove chests? (46 in Trove, 23 in Reservoir)

# Gallery painting puzzles
# Boiler solve
# Well Drained
# Pool Drained
# Room Upgrades

# Chess Puzzle (Pieces + Castling)

# Possible locations that are currently Events:
# Ascend the Throne
# Unseal Blue Doors
# Levers

locations = trophies | safes_and_small_gates | mora_jai_boxes | floorplans | shop_items | upgrade_disks | keys | shuffled_sanctum_solves | progressive_sanctum_solves | misc_locations | item_pickups | workshop_contraptions | doors_walls_and_gates

LOCATIONS_BY_GROUPS |= {
    "Trophies": set(trophies),
    "Safes and Small Gates": set(safes_and_small_gates),
    "Mora Jai Boxes": set(mora_jai_boxes),
    "Floorplans": set(floorplans),
    "Shop Items": set(shop_items),
    "Upgrade Disks": set(upgrade_disks),
    "Keys": set(keys),
    "Sanctums": set(shuffled_sanctum_solves) | set(progressive_sanctum_solves),
    "Miscellaneous": set(misc_locations),
    "Item Pickups": set(item_pickups),
    "Workshop Contraptions": set(workshop_contraptions),
    "Doors, Walls, and Gates": set(doors_walls_and_gates),
    GIFT_SHOP: set(gift_shop_items),
    BOOKSHOP: set(bookshop_items),
    "Armory Purchases": {f"First Pickup - {k}" for k in armory_items},
}