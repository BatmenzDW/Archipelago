from collections.abc import Mapping
from typing import Any, List, Set, ClassVar
import warnings
from typing import Any, List, Set, ClassVar
import warnings

# Imports of base Archipelago modules must be absolute.
from BaseClasses import Item, Location, MultiWorld
from worlds.AutoWorld import World

from Options import OptionError
from .constants import *
# Imports of your world's files must be relative.
from . import items, locations, regions, rules, web_world
from . import (
    options as blue_prince_options,
)  # rename due to a name conflict with World.options


class BluePrinceWorld(World):
    """
    Blue Prince is a puzzle-adventure Roguelite where the player takes on the role of
    Simon P Jones as he explores the Mt. Holly estate, bequeathed to him in the will
    of his great uncle, Herbert S. Sinclair. The only stipulation is that Simon must
    discover a hidden 46th room within the mansion thereon to secure his inheritance.
    """

    game = "Blue Prince"

    # Set the Web World
    web = web_world.BluePrinceWebWorld()

    topology_present = True

    # Set the Options
    options_dataclass = blue_prince_options.BluePrinceOptions
    options: blue_prince_options.BluePrinceOptions # type: ignore

    # Our world class must have a static location_name_to_id and item_name_to_id defined.
    # We define these in regions.py and items.py respectively, so we just set them here.
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    # Technically, Simon starts in the Entrance Hall, but for lore reasons, Starting at The Campsite is also acceptable, and is not a "room"
    # We will have to rework this when we add dare mode
    origin_region_name = CAMPSITE

    starting_rooms : List  # populated in items.py if room_draft_sanity is on, otherwise remains empty and unused
    shop_item_prices : dict[str, int] # populated in rules.py based on CostRando option
    morajai_box_color_codes : dict[str, str] # populated in rules.py based on MoraJaiRando option

    item_name_groups = ITEMS_BY_GROUPS
    location_name_groups = LOCATIONS_BY_GROUPS

    # Dares for dares mode
    dares : Set[str]

    # "soft"/"glitched" location access fake item for UT
    glitches_item_name = "Does it never end?"

    # This defines the map page file locations for ut
    tracker_world: ClassVar[dict[str, Any]] = {
        "map_page_folder": "tracker",
        "map_page_maps": "maps/maps.json",
        "map_page_locations": [
            "locations/Rooms 001-012.json",
            "locations/Rooms 013-024.json",
            "locations/Rooms 025-036.json",
            "locations/Rooms 037-046.json",
            "locations/Bedrooms.json",
            "locations/Hallways.json",
            "locations/Green Rooms.json",
            "locations/Shops.json",
            "locations/Red Rooms.json",
            "locations/Studio Additions.json",
            "locations/Found Floorplans.json",
            "locations/Outer Rooms.json",
            "locations/The Grounds.json",
            "locations/Underground.json"
        ],
        "map_page_item_layouts_right": [
            {
                "name": "ROOMS 001-012", "orientation": "lr", "cols": 4, 
                "items": [THE_FOUNDATION, ENTRANCE_HALL, SPARE_ROOM, ROTUNDA, PARLOR, BILLIARD_ROOM, GALLERY, ROOM_8, KEY_8, CLOSET, WALK_IN_CLOSET, ATTIC, STOREROOM],
                "item_size": (64, 64)
            },
            {
                "name": "ROOMS 013-024", "orientation": "lr", "cols": 4,
                "items": [NOOK, GARAGE, MUSIC_ROOM, LOCKER_ROOM, DEN, WINE_CELLAR, TROPHY_ROOM, BALLROOM, PANTRY, RUMPUS_ROOM, VAULT, OFFICE],
                "item_size": (64, 64)
            },
            {
                "name": "ROOMS 025-036", "orientation": "lr", "cols": 4,
                "items": [DRAWING_ROOM, STUDY, LIBRARY, CHAMBER_OF_MIRRORS, THE_POOL, DRAFTING_STUDIO, UTILITY_CLOSET, BOILER_ROOM, PUMP_ROOM, SECURITY, WORKSHOP, LABORATORY],
                "item_size": (64, 64)
            },
            {
                "name": "ROOMS 037-046", "orientation": "lr", "cols": 4,
                "items": [SAUNA, COAT_CHECK, MAIL_ROOM, FREEZER, DINING_ROOM, OBSERVATORY, CONFERENCE_ROOM, AQUARIUM, ANTECHAMBER, ROOM_46],
                "item_size": (64, 64)
            },
            {
                "name": "BEDROOMS", "orientation": "lr", "cols": 4,
                "items": [BEDROOM, BOUDOIR, GUEST_BEDROOM, NURSERY, SERVANTS_QUARTERS, BUNK_ROOM, HER_LADYSHIPS_CHAMBER, MASTER_BEDROOM],
                "item_size": (64, 64)
            },
            {
                "name": "HALLWAYS", "orientation": "lr", "cols": 4,
                "items": [HALLWAY, WEST_WING_HALL, EAST_WING_HALL, CORRIDOR, PASSAGEWAY, SECRET_PASSAGE, FOYER, GREAT_HALL],
                "item_size": (64, 64)
            },
            {
                "name": "GREEN ROOMS", "orientation": "lr", "cols": 4,
                "items": [TERRACE, PATIO, COURTYARD, CLOISTER, VERANDA, GREENHOUSE, MORNING_ROOM, SECRET_GARDEN, SECRET_GARDEN_KEY],
                "item_size": (64, 64)
            },
            {
                "name": "SHOPS", "orientation": "lr", "cols": 4,
                "items": [COMMISSARY, KITCHEN, LOCKSMITH, SHOWROOM, LAUNDRY_ROOM, BOOKSHOP, THE_ARMORY, GIFT_SHOP],
                "item_size": (64, 64)
            },
            {
                "name": "RED ROOMS", "orientation": "lr", "cols": 4,
                "items": [LAVATORY, CHAPEL, MAIDS_CHAMBER, ARCHIVES, GYMNASIUM, DARKROOM, WEIGHT_ROOM, FURNACE],
                "item_size": (64, 64)
            },
            {
                "name": "STUDIO ADDITIONS", "orientation": "lr", "cols": 4,
                "items": [DOVECOTE, THE_KENNEL, CLOCK_TOWER, PROGRESSIVE_CLASSROOM, SOLARIUM, DORMITORY, VESTIBULE, CASINO],
                "item_size": (64, 64)
            },
            {
                "name": "FOUND FLOORPLANS", "orientation": "lr", "cols": 4,
                "items": [PLANETARIUM, MECHANARIUM, TREASURE_TROVE, THRONE_ROOM, TUNNEL, CONSERVATORY, LOST_AND_FOUND, CLOSED_EXHIBIT],
                "item_size": (64, 64)
            },
            {
                "name": "OUTER ROOMS", "orientation": "lr", "cols": 4,
                "items": [TOOLSHED, SHELTER, SCHOOLHOUSE, SHRINE, ROOT_CELLAR, HOVEL, TRADING_POST, TOMB],
                "item_size": (64, 64)
            }
        ],
        "map_page_item_layouts_bottom": [
            {
                "name": "Permanent Additions", "orientation": "ud", "rows": 1,
                "items": [WEST_GATE_PATH, GEMSTONE_CAVERNS, APPLE_ORCHARD, BLACKBRIDGE_GROTTO, SATELLITE_DISH], # TODO: Add Blue Tents to this list
                "item_size": (64, 64)
            }
        ],
        "map_page_item_layouts_left": [
            {
                "name": "Permanent Currency", "orientation": "lr", "cols": 6,
                "items": ["1 Allowance"],
                "item_size": (64, 64)
            },
            {
                "name": "Standard Items", "orientation": "lr", "cols": 6,
                "items": [BATTERY_PACK, BROKEN_LEVER, COIN_PURSE, COMPASS, COUPON_BOOK, CROWN, CURSED_EFFIGY, GEAR_WRENCH, HALL_PASS, LOCK_PICK_KIT, 
                          LUCKY_RABBITS_FOOT, LUNCH_BOX, MAGNIFYING_GLASS, METAL_DETECTOR, MICROCHIP_1, MICROCHIP_2, MICROCHIP_3, PAPER_CROWN,
                          REPELLANT, ROYAL_SCEPTER, RUNNING_SHOES, SALT_SHAKER, SHOVEL, SLEDGE_HAMMER, SLEEPING_MASK, STOPWATCH, TELESCOPE, 
                          TREASURE_MAP, WATERING_CAN],
                "item_size": (128, 128)
            },
            {
                "name": "Workshop Items", "orientation": "lr", "cols": 4,
                "items": [BURNING_GLASS, DETECTOR_SHOVEL, DOWSING_ROD, JACK_HAMMER, LUCKY_PURSE, PICK_SOUND_AMPLIFIER, POWER_HAMMER, ELECTROMAGNET],
                "item_size": (128, 128)
            },
            {
                "name": "Showroom Items", "orientation": "lr", "cols": 5,
                "items": [CHRONOGRAPH, EMERALD_BRACELET, MOON_PENDANT, ORNATE_COMPASS, SILVER_SPOON],
                "item_size": (128, 128)
            },
            {
                "name": "Armory Items", "orientation": "lr", "cols": 4,
                "items": [KNIGHTS_SHIELD, MORNING_STAR, THE_AXE, TORCH],
                "item_size": (128, 128)
            },
            {
                "name": "Keys", "orientation": "lr", "cols": 6,
                "items": [BASEMENT_KEY, CAR_KEYS, DIARY_KEY, KEY_8, KEY_OF_ARIES, KEYCARD, MASTER_KEY, PRISM_KEY_0, SECRET_GARDEN_KEY, SILVER_KEY, VAULT_KEY_149, VAULT_KEY_233, VAULT_KEY_304, VAULT_KEY_370, WIND_UP_KEY],
                "item_size": (128, 128)
            },
            {
                "name": "Cabinet Keys", "orientation": "lr", "cols": 3,
                "items": [CABINET_KEY_1, CABINET_KEY_2, CABINET_KEY_3],
                "item_size": (128, 128)
            },
            {
                "name": "Sanctum Keys", "orientation": "lr", "cols": 4,
                "items": [SANCTUM_KEY_ANTECHAMBER, SANCTUM_KEY_VAULT, SANCTUM_KEY_CLOCK_TOWER, SANCTUM_KEY_RESERVOIR, SANCTUM_KEY_THRONE_ROOM, SANCTUM_KEY_SAFEHOUSE, SANCTUM_KEY_MUSIC_ROOM, SANCTUM_KEY_MECHANARIUM],
                "item_size": (128, 128)
            },
            {
                "name": "Upgrade Disks", "orientation": "lr", "cols": 6,
                "items": [UPGRADE_DISK_COMMISSARY, UPGRADE_DISK_OFFICE, UPGRADE_DISK_GARAGE, UPGRADE_DISK_FOUNDATION, UPGRADE_DISK_GREAT_HALL, 
                          UPGRADE_DISK_MORNING_ROOM, UPGRADE_DISK_HER_LADYSHIPS_CHAMBER, UPGRADE_DISK_VAULT, UPGRADE_DISK_ARCHIVES, UPGRADE_DISK_FREEZER, 
                          UPGRADE_DISK_TOMB, UPGRADE_DISK_LOST_AND_FOUND, UPGRADE_DISK_MECHANARIUM, UPGRADE_DISK_ABANDONED_MINE, UPGRADE_DISK_TRADING_POST_TRADE, 
                          UPGRADE_DISK_TRADING_POST_DYNAMITE],
                "item_size": (128, 128)
            }
        ],
        "item_page_items": [
            "items/Rooms.json",
            "items/Items.json"
        ],
        "item_page_item_layouts": [
            {
                "name": "Permanent Currency", "orientation": "lr", "cols": 4,
                "items": ["1 Allowance"],
                "item_size": (64, 64)
            },
            {
                "name": "Standard Items", "orientation": "lr", "cols": 5,
                "items": [BATTERY_PACK, BROKEN_LEVER, COIN_PURSE, COMPASS, COUPON_BOOK, CROWN, CURSED_EFFIGY, GEAR_WRENCH, HALL_PASS, LOCK_PICK_KIT, 
                            LUCKY_RABBITS_FOOT, LUNCH_BOX, MAGNIFYING_GLASS, METAL_DETECTOR, MICROCHIP_1, MICROCHIP_2, MICROCHIP_3, PAPER_CROWN,
                            REPELLANT, ROYAL_SCEPTER, RUNNING_SHOES, SALT_SHAKER, SHOVEL, SLEDGE_HAMMER, SLEEPING_MASK, STOPWATCH, TELESCOPE, 
                            TREASURE_MAP, WATERING_CAN],
                "item_size": (128, 128)
            },
            {
                "name": "Workshop Items", "orientation": "lr", "cols": 5,
                "items": [BURNING_GLASS, DETECTOR_SHOVEL, DOWSING_ROD, JACK_HAMMER, LUCKY_PURSE, PICK_SOUND_AMPLIFIER, POWER_HAMMER, ELECTROMAGNET],
                "item_size": (128, 128)
            },
            {
                "name": "Showroom Items", "orientation": "lr", "cols": 5,
                "items": [CHRONOGRAPH, EMERALD_BRACELET, MOON_PENDANT, ORNATE_COMPASS, SILVER_SPOON],
                "item_size": (128, 128)
            },
            {
                "name": "Armory Items", "orientation": "lr", "cols": 5,
                "items": [KNIGHTS_SHIELD, MORNING_STAR, THE_AXE, TORCH],
                "item_size": (128, 128)
            },
            {
                "name": "Keys", "orientation": "lr", "cols": 5,
                "items": [BASEMENT_KEY, CAR_KEYS, DIARY_KEY, KEY_8, KEY_OF_ARIES, KEYCARD, MASTER_KEY, PRISM_KEY_0, SECRET_GARDEN_KEY, SILVER_KEY, VAULT_KEY_149, VAULT_KEY_233, VAULT_KEY_304, VAULT_KEY_370, WIND_UP_KEY],
                "item_size": (128, 128)
            },
            {
                "name": "Cabinet Keys", "orientation": "lr", "cols": 3,
                "items": [CABINET_KEY_1, CABINET_KEY_2, CABINET_KEY_3],
                "item_size": (128, 128)
            },
            {
                "name": "Sanctum Keys", "orientation": "lr", "cols": 4,
                "items": [SANCTUM_KEY_ANTECHAMBER, SANCTUM_KEY_VAULT, SANCTUM_KEY_CLOCK_TOWER, SANCTUM_KEY_RESERVOIR, SANCTUM_KEY_THRONE_ROOM, SANCTUM_KEY_SAFEHOUSE, SANCTUM_KEY_MUSIC_ROOM, SANCTUM_KEY_MECHANARIUM],
                "item_size": (128, 128)
            },
            {
                "name": "Upgrade Disks", "orientation": "lr", "cols": 5,
                "items": [UPGRADE_DISK_COMMISSARY, UPGRADE_DISK_OFFICE, UPGRADE_DISK_GARAGE, UPGRADE_DISK_FOUNDATION, UPGRADE_DISK_GREAT_HALL, 
                            UPGRADE_DISK_MORNING_ROOM, UPGRADE_DISK_HER_LADYSHIPS_CHAMBER, UPGRADE_DISK_VAULT, UPGRADE_DISK_ARCHIVES, UPGRADE_DISK_FREEZER, 
                            UPGRADE_DISK_TOMB, UPGRADE_DISK_LOST_AND_FOUND, UPGRADE_DISK_MECHANARIUM, UPGRADE_DISK_ABANDONED_MINE, UPGRADE_DISK_TRADING_POST_TRADE, 
                            UPGRADE_DISK_TRADING_POST_DYNAMITE],
                "item_size": (128, 128)
            }
        ],
    }

    def __init__(self, multiworld: "MultiWorld", player: int):
        super().__init__(multiworld, player)
        self.starting_rooms = []
        self.shop_item_prices = {}
        self.morajai_box_color_codes = {}
        self.dares = set()

    # validate settings early in the generation process
    def generate_early(self) -> None:
        if sum(self.options.filler_item_distribution.value.values()) == 0:
            raise OptionError("Filler item distribution cannot be empty or have 0 total weight.")

        if self.options.trap_percentage.value > 0 and sum(self.options.trap_type_distribution.value.values()) == 0:
            raise OptionError("Trap type distribution cannot be empty when trap percentage is greater than 0.")

        if self.options.item_logic_mode.value <= 1 and self.options.trophy_sanity == True:
            raise OptionError("Trophy Sanity requires at least complex item logic.")

        if self.options.goal_type > blue_prince_options.GoalType.option_room46 and not self.options.dev_testing:
            if self.options.goal_type > blue_prince_options.GoalType.option_sanctum:
                raise OptionError("Goals past sanctum solves are not implemented.")
            else:
                warnings.warn("Sanctums Solves is not fully implemented.")

    # # Our world class must have certain functions ("steps") that get called during generation.
    # # The main ones are: create_regions, set_rules, create_items.
    # # For better structure and readability, we put each of these in their own file.
    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.BluePrinceItem:    
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)
    
    def fill_hook(self,
                  progitempool: List["Item"],
                  usefulitempool: List["Item"],
                  filleritempool: List["Item"],
                  fill_locations: List["Location"]) -> None:
        # Very experimental, probably breaks stuff with generation when another world is involved
        locations.force_special_location_conditions(self, progitempool, usefulitempool, filleritempool, fill_locations)

    # There may be data that the game client will need to modify the behavior of the game.
    # This is what slot_data exists for. Upon every client connection, the slot's slot_data is sent to the client.
    # slot_data is just a dictionary using basic types, that will be converted to json when sent to the client.
    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        slot_data = self.options.as_dict(
            "room_draft_sanity",
            "locked_trunks_common",
            "locked_trunks_rare",
            "locked_trunks_complex",
            "extra_trunk_chance",
            "standard_item_sanity",
            "workshop_sanity",
            "upgrade_disk_sanity",
            "key_sanity",
            "special_shop_sanity",
            "item_logic_mode",
            "filler_item_distribution",
            "trap_type_distribution",
            "trap_percentage",
            "death_link_type",
            "death_link_grace",
            "death_link_protection",
            "death_link_monk_exception",
            "max_queued_deathlinks",
            "goal_type",
            "goal_sanctum_solves",
            "start_inventory",
        )
        slot_data["starting_rooms"] = [room.name for room in self.starting_rooms]
        slot_data["shop_item_prices"] = self.shop_item_prices
        slot_data["mora_jai_box_color_codes"] = self.morajai_box_color_codes
        slot_data["dares"] = self.dares
        slot_data["world_version"] = self.world_version
        return slot_data

    # This is for Universal Tracker
    # Allows UT to get the world state without needing the player yaml
    # def interpret_slot_data(self, slot_data: dict[str, Any]):
        
    #     pass