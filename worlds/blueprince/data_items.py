from .constants import *

from . import utils
from BaseClasses import Item, ItemClassification

# TODO: Maybe replace these with a single progressive item
upgrade_disks = {
    UPGRADE_DISK_COMMISSARY: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2801,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_OFFICE: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2802,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_GARAGE: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2803,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_FOUNDATION: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2804,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_GREAT_HALL: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2805,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_MORNING_ROOM: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2806,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_HER_LADYSHIPS_CHAMBER: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2807,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_VAULT: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2808,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_ARCHIVES: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2809,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_FREEZER: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2810,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_TOMB: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2811,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_LOST_AND_FOUND: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2812,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_MECHANARIUM: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2813,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_ABANDONED_MINE: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2814,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_TRADING_POST_TRADE: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2815,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    UPGRADE_DISK_TRADING_POST_DYNAMITE: {
        ITEM_ELEMENT_INDEX_KEY: 28,
        ITEM_ID_KEY: 2816,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
}

# TODO: Maybe replace these with a single progressive item
sanctum_keys = {
    SANCTUM_KEY_ANTECHAMBER: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_VAULT: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_CLOCK_TOWER: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_RESERVOIR: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_THRONE_ROOM: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_SAFEHOUSE: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9006,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_MUSIC_ROOM: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9007,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
    SANCTUM_KEY_MECHANARIUM: {
        ITEM_ELEMENT_INDEX_KEY: 9,
        ITEM_ID_KEY: 9008,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        OPTIONS_REQUIREMENT: utils.is_sanctums_progressive
    },
}

sanctum_unlocks = {
    f"Sanctum Unlock - {SANCTUMS[i]}": {
        ITEM_ID_KEY: 9011 + i,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        MIN_GOAL: SANCTUMS_GOAL,
        OPTIONS_REQUIREMENT: utils.is_sanctums_shuffled
    }
    for i in range(len(SANCTUMS))
}

keys = {
    CAR_KEYS: {
        ITEM_ELEMENT_INDEX_KEY: 3,
        ITEM_ID_KEY: 10003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    KEYCARD: {
        ITEM_ELEMENT_INDEX_KEY: 10,
        ITEM_ID_KEY: 10010,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    SILVER_KEY: {
        ITEM_ELEMENT_INDEX_KEY: 19,
        ITEM_ID_KEY: 10019,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    KEY_8: {
        ITEM_ELEMENT_INDEX_KEY: 27,
        ITEM_ID_KEY: 10027,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    BASEMENT_KEY: {
        ITEM_ELEMENT_INDEX_KEY: 0,
        ITEM_ID_KEY: 10000,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        MIN_GOAL: ROOM46_GOAL
    },
    VAULT_KEY_149: {
        ITEM_ELEMENT_INDEX_KEY: 22,
        ITEM_ID_KEY: 10022,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    VAULT_KEY_233: {
        ITEM_ELEMENT_INDEX_KEY: 23,
        ITEM_ID_KEY: 10023,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    VAULT_KEY_304: {
        ITEM_ELEMENT_INDEX_KEY: 24,
        ITEM_ID_KEY: 10024,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    VAULT_KEY_370: {
        ITEM_ELEMENT_INDEX_KEY: 25,
        ITEM_ID_KEY: 10025,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    DIARY_KEY: {
        ITEM_ELEMENT_INDEX_KEY: 42,
        ITEM_ID_KEY: 10042,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    CABINET_KEY_1: {
        ITEM_ELEMENT_INDEX_KEY: 45,
        ITEM_ID_KEY: 10045,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    CABINET_KEY_2: {
        ITEM_ELEMENT_INDEX_KEY: 46,
        ITEM_ID_KEY: 10046,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    CABINET_KEY_3: {
        ITEM_ELEMENT_INDEX_KEY: 46,
        ITEM_ID_KEY: 10047,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    PRISM_KEY_0: {
        # Known exception to formatting. Keeping consistent with game format.
        ITEM_ELEMENT_INDEX_KEY: 50,
        ITEM_ID_KEY: 10050,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    KEY_OF_ARIES: {
        # Known exception to formatting. Keeping consistent with game format.
        ITEM_ELEMENT_INDEX_KEY: 51,
        ITEM_ID_KEY: 10051,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    SECRET_GARDEN_KEY: {
        ITEM_ELEMENT_INDEX_KEY: 17,
        ITEM_ID_KEY: 10017,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    MICROCHIP_1: {
        ITEM_ELEMENT_INDEX_KEY: 39,
        ITEM_ID_KEY: 10039,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    MICROCHIP_2: {
        ITEM_ELEMENT_INDEX_KEY: 40,
        ITEM_ID_KEY: 10040,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    MICROCHIP_3: {
        ITEM_ELEMENT_INDEX_KEY: 41,
        ITEM_ID_KEY: 10041,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
} | sanctum_keys

showroom_items = {
    CHRONOGRAPH: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 2001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    EMERALD_BRACELET: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 2002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    MASTER_KEY: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 2003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    MOON_PENDANT: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 2004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    ORNATE_COMPASS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 2005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    SILVER_SPOON: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 2006,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
}
armory_items = {
    MORNING_STAR: {
        ITEM_ELEMENT_INDEX_KEY: 35,
        ITEM_ID_KEY: 1035,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    THE_AXE: {
        ITEM_ELEMENT_INDEX_KEY: 36,
        ITEM_ID_KEY: 1036,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    TORCH: {
        ITEM_ELEMENT_INDEX_KEY: 37,
        ITEM_ID_KEY: 1037,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    KNIGHTS_SHIELD: {
        ITEM_ELEMENT_INDEX_KEY: 38,
        ITEM_ID_KEY: 1038,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
    },
}

other_items = {
    BATTERY_PACK: {
        ITEM_ELEMENT_INDEX_KEY: 1,
        ITEM_ID_KEY: 1001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    BROKEN_LEVER: {
        ITEM_ELEMENT_INDEX_KEY: 2,
        ITEM_ID_KEY: 1002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    MAGNIFYING_GLASS: {
        ITEM_ELEMENT_INDEX_KEY: 13,
        ITEM_ID_KEY: 1013,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    METAL_DETECTOR: {
        ITEM_ELEMENT_INDEX_KEY: 14,
        ITEM_ID_KEY: 1014,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    SHOVEL: {
        ITEM_ELEMENT_INDEX_KEY: 18,
        ITEM_ID_KEY: 1018,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    SLEDGE_HAMMER: {
        ITEM_ELEMENT_INDEX_KEY: 20,
        ITEM_ID_KEY: 1020,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    TELESCOPE: {
        ITEM_ELEMENT_INDEX_KEY: 34,
        ITEM_ID_KEY: 1034,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    RUNNING_SHOES: {
        ITEM_ELEMENT_INDEX_KEY: 15,
        ITEM_ID_KEY: 1015,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    SALT_SHAKER: {
        ITEM_ELEMENT_INDEX_KEY: 16,
        ITEM_ID_KEY: 1016,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    SLEEPING_MASK: {
        ITEM_ELEMENT_INDEX_KEY: 21,
        ITEM_ID_KEY: 1021,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    COIN_PURSE: {
        ITEM_ELEMENT_INDEX_KEY: 4,
        ITEM_ID_KEY: 1004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
    },
    COUPON_BOOK: {
        ITEM_ELEMENT_INDEX_KEY: 6,
        ITEM_ID_KEY: 1006,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    LOCK_PICK_KIT: {
        ITEM_ELEMENT_INDEX_KEY: 11,
        ITEM_ID_KEY: 1011,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
    },
    LUCKY_RABBITS_FOOT: {
        ITEM_ELEMENT_INDEX_KEY: 12,
        ITEM_ID_KEY: 1012,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
    },
    TREASURE_MAP: {
        ITEM_ELEMENT_INDEX_KEY: 26,
        ITEM_ID_KEY: 1026,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    STOPWATCH: {
        ITEM_ELEMENT_INDEX_KEY: 29,
        ITEM_ID_KEY: 1029,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    REPELLENT: {
        ITEM_ELEMENT_INDEX_KEY: 30,
        ITEM_ID_KEY: 1030,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    WATERING_CAN: {
        ITEM_ELEMENT_INDEX_KEY: 31,
        ITEM_ID_KEY: 1031,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
    HALL_PASS: {
        ITEM_ELEMENT_INDEX_KEY: 32,
        ITEM_ID_KEY: 1032,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    LUNCH_BOX: {
        ITEM_ELEMENT_INDEX_KEY: 43,
        ITEM_ID_KEY: 1043,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    CURSED_EFFIGY: {
        ITEM_ELEMENT_INDEX_KEY: 44,
        ITEM_ID_KEY: 1044,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        MIN_GOAL: SANCTUMS_GOAL,
    },
    CROWN: {
        ITEM_ELEMENT_INDEX_KEY: 47,
        ITEM_ID_KEY: 1047,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        MIN_GOAL: ASCEND_GOAL,
    },
    PAPER_CROWN: {
        ITEM_ELEMENT_INDEX_KEY: 48,
        ITEM_ID_KEY: 1048,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    ROYAL_SCEPTER: {
        ITEM_ELEMENT_INDEX_KEY: 49,
        ITEM_ID_KEY: 1049,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        MIN_GOAL: ASCEND_GOAL,
    },
    GEAR_WRENCH: {
        ITEM_ELEMENT_INDEX_KEY: 33,
        ITEM_ID_KEY: 1033,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
    },
    COMPASS: {
        ITEM_ELEMENT_INDEX_KEY: 5,
        ITEM_ID_KEY: 1005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
    },
}

workshop_items = {
    BURNING_GLASS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    DETECTOR_SHOVEL: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    DOWSING_ROD: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
    },
    ELECTROMAGNET: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    JACK_HAMMER: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized | ItemClassification.useful,
    },
    LUCKY_PURSE: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3006,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    PICK_SOUND_AMPLIFIER: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3007,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    POWER_HAMMER: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 3008,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression | ItemClassification.useful,
    },
}

# These are not used rn
upgrade_items = {
    IVORY_DICE: {
        ITEM_ELEMENT_INDEX_KEY: 8,
        ITEM_ID_KEY: 1008,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    ALLOWANCE_TOKENS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 7001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    CUPCAKE_MESH: {
        ITEM_ELEMENT_INDEX_KEY: 7,
        ITEM_ID_KEY: 1007,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.useful,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
}

gift_shop_items = {
    MT_HOLLY_TEE: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 4001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    GIFT_SHOP_LUNCH_BOX: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 4002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    SWIM_TRUNKS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 4003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing | ItemClassification.useful,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    SWIM_BIRD_PLUSHIE: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 4004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    BLUE_TENTS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 4005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler | ItemClassification.useful,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    CURSED_COFFERS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 4006,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
        MIN_GOAL: SANCTUMS_GOAL,
    },
}

# TODO: Maybe replace these with a single progressive item
bookshop_items = {
    HISTORY_OF_ORINDIA_1ST_ED: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 5001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    A_NEW_CLUE: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 5002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    THE_CURSE_OF_BLACK_BRIDGE: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 5003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression_deprioritized_skip_balancing,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    REALM_AND_RUNE: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 5004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    DRAFTING_STRATEGY_ARCHITECTURAL_DIGEST_VOL_4: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 5005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
    DRAFTING_STRATEGY_ARCHITECTURAL_DIGEST_VOL_5: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 5006,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.filler,
        IMPLEMENTATION_STATUS: NOT_IMPLEMENTED,
    },
}

permanent_unlocks = {
    BLACKBRIDGE_GROTTO: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 6001,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    GEMSTONE_CAVERNS: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 6002,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    APPLE_ORCHARD: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 6003,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    SATELLITE_DISH: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 6004,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
    WEST_GATE_PATH: {
        ITEM_ELEMENT_INDEX_KEY: NO_ITEM_ELEMENT_INDEX,
        ITEM_ID_KEY: 6005,
        ITEM_ITEM_CLASSIFICATION_KEY: ItemClassification.progression,
    },
} | sanctum_unlocks

shop_items = gift_shop_items | bookshop_items | showroom_items | armory_items

# 
# Items to add:
# 

all_items_excluding_upgrade_items = upgrade_disks | keys | workshop_items | shop_items | other_items | permanent_unlocks
all_items = all_items_excluding_upgrade_items | upgrade_items

#############################
# TRADING POST TIER LOOKUPS #
#############################

TRADING_POST_TIER1 = {
    TRADING_POST_GIVE: [
        BATTERY_PACK,
        MAGNIFYING_GLASS,
        SALT_SHAKER,
        SLEEPING_MASK,
        BROKEN_LEVER,
    ],
    TRADING_POST_RECEIVE: [
        BATTERY_PACK,
        MAGNIFYING_GLASS,
        SALT_SHAKER,
        SLEEPING_MASK,
        BROKEN_LEVER,
    ],
}
TRADING_POST_TIER2 = {
    TRADING_POST_GIVE: [
        CAR_KEYS,
        COIN_PURSE,
        COMPASS,
        COUPON_BOOK,
        SHOVEL,
        SLEDGE_HAMMER,
    ],
    TRADING_POST_RECEIVE: [
        CAR_KEYS,
        COIN_PURSE,
        COMPASS,
        COUPON_BOOK,
        SHOVEL,
        SLEDGE_HAMMER,
        MICROCHIP_1,
        MICROCHIP_2,
        MICROCHIP_3,
        TREASURE_MAP,
        WIND_UP_KEY,
    ],
}
TRADING_POST_TIER3 = {
    TRADING_POST_GIVE: [
        KEYCARD,
        LOCK_PICK_KIT,
        LUCKY_RABBITS_FOOT,
        METAL_DETECTOR,
        RUNNING_SHOES,
        SILVER_KEY,
        VAULT_KEY_149,
        VAULT_KEY_233,
        VAULT_KEY_304,
        VAULT_KEY_370,
    ],
    TRADING_POST_RECEIVE: [
        KEYCARD,
        LOCK_PICK_KIT,
        LUCKY_RABBITS_FOOT,
        METAL_DETECTOR,
        RUNNING_SHOES,
        SILVER_KEY,
        VAULT_KEY_149,
        VAULT_KEY_233,
        VAULT_KEY_304,
        VAULT_KEY_370,
        THE_AXE,
        KNIGHTS_SHIELD,
        MORNING_STAR,
        TORCH,
        MOON_PENDANT,
        SILVER_SPOON,
    ],
}
TRADING_POST_TIER4 = {
    TRADING_POST_GIVE: [
        GEAR_WRENCH,
        HALL_PASS,
        PRISM_KEY_0,
        SECRET_GARDEN_KEY,
        TELESCOPE,
    ],
    TRADING_POST_RECEIVE: [
        GEAR_WRENCH,
        HALL_PASS,
        PRISM_KEY_0,
        SECRET_GARDEN_KEY,
        TELESCOPE,
        BURNING_GLASS,
        DETECTOR_SHOVEL,
        DOWSING_ROD,
        ELECTROMAGNET,
        JACK_HAMMER,
        LUCKY_PURSE,
        PICK_SOUND_AMPLIFIER,
        POWER_HAMMER,
        BASEMENT_KEY,
        DIARY_KEY,
        KEY_8,
        CHRONOGRAPH,
        LUNCH_BOX,
        REPELLENT,
        STOPWATCH,
        WATERING_CAN,
        UPGRADE_DISK_TRADING_POST_TRADE,
    ],
}

# None of the Tier 5 items can be received, so there's no point in defining it atm

ITEMS_BY_GROUPS |= {
    "Upgrade Disks": set(upgrade_disks),
    "Sanctum Keys": set(sanctum_keys),
    "Keys": set(keys),
    "Showroom Items": set(showroom_items),
    "Armory Items": set(armory_items),
    "Bookshop Items": set(bookshop_items),
    "Workshop Items": set(workshop_items),
    "Standard Items": set(other_items),
    "Permanent Unlocks": set(permanent_unlocks),
}