#####################
# OPTIONS CONSTANTS #
#####################

from typing import Dict, Set


ROOM_DRAFT_SANITY = "room_draft_sanity"
STANDARD_ITEM_SANITY = "standard_item_sanity"
WORKSHOP_SANITY = "workshop_sanity"
UPGRADE_DISK_SANITY = "upgrade_disk_sanity"
KEY_SANITY = "key_sanity"
SPECIAL_SHOP_SANITY = "special_shop_sanity"

SANITY_TYPE_KEY = "sanity_type"
NONSANITY_LOCATION_KEY = "nonsanity_location_item"

IMPLEMENTATION_STATUS = "implementation_status"
LOCATION_IMPLEMENTATION_STATUS = "location_implementation_status"
NOT_IMPLEMENTED = "not_implemented"
IMPLEMENTED = "implemented"

MIN_GOAL = "min_goal"
ANTECHAMBER_GOAL = "antechamber"
ROOM46_GOAL = "room46"
SANCTUMS_GOAL = "sanctums"
ASCEND_GOAL = "ascend"
TUNNEL_GOAL = "tunnel"
BLUEPRINTS_GOAL = "blueprints"
GOALS = [ANTECHAMBER_GOAL, ROOM46_GOAL, SANCTUMS_GOAL, ASCEND_GOAL, TUNNEL_GOAL, BLUEPRINTS_GOAL]

OPTIONS_REQUIREMENT = "options_requirement"

######################
# ITEM KEY CONSTANTS #
######################

# Defines the key for setting the data in a room's info-dict. Used specifically to define what item classification a room is.
ROOM_ITEM_CLASSIFICATION_KEY = "item_classification"
# Defines the key for setting the data in a room's info-dict. Used specifically to define what ID the room is as an item.
ROOM_ITEM_ID_KEY = "item_id"
# Defines the key for setting the data in a room's info-dict. Used specifically to define the key for the array of where the room can be selected.
ROOM_PICK_POSITIONS_KEY = "room_picker_positions"
# Defines the key for setting the data in a room's info-dict. Used specifically to define how many spots the room can place an item like a shovel.
ROOM_ITEM_SPOT_COUNT_KEY = "item_spot_count"
# Defines which trunk spawn setting a room should be affected by.
ROOM_CHEST_SPOT_TYPE_KEY = "chest_spot_type"
# Defines the key for setting the data in a room's info-dict. Used specifically to define how many chest spots the room can have.
ROOM_CHEST_SPOT_COUNT_KEY = "chest_spot_count"
# defines the key for setting the data in a room's info-dict. Used specifically to define which chess piece is in a room
ROOM_CHESS_PIECE_KEY = "chess_piece"
# Defines the key for setting the data in a room's info-dict. Used specifically to define the general shape of the room for path calculations.
ROOM_LAYOUT_TYPE_KEY = "room_layout"
# room location type key is a key used to set if a room is from the outer rooms
OUTER_ROOM_KEY = "is_outer_room"

INNER_ROOM_KEY = "is_inner_room"

##################
# ITEM CONSTANTS #
##################

ROOM_MULTIPLIER = 100_000

ROOM_CHEST_SPOT_COMMON = "common"
ROOM_CHEST_SPOT_RARE = "rare"
ROOM_CHEST_SPOT_COMPLEX = "complex"

# One of the room layout types. Specifically, for dead-end rooms
ROOM_LAYOUT_TYPE_D = "room_layout_type_d"
# One of the room layout types. Specifically, for rooms with 3 entrances
ROOM_LAYOUT_TYPE_T = "room_layout_type_t"
# One of the room layout types. Specifically, for rooms with 2 entrances inline
ROOM_LAYOUT_TYPE_I = "room_layout_type_i"
# One of the room layout types. Specifically, for rooms with 2 entrances NOT inline
ROOM_LAYOUT_TYPE_J = "room_layout_type_j"
# One of the room layout types. Specifically, for rooms with 4 entrances.
ROOM_LAYOUT_TYPE_X = "room_layout_type_x"


# Chess piece values for the room having each of the different chess pieces.
CHESS_PIECE_ROOK = "Rook"
CHESS_PIECE_QUEEN = "Queen"
CHESS_PIECE_KING = "King"
CHESS_PIECE_KNIGHT = "Knight"
CHESS_PIECE_BISHOP = "Bishop"
CHESS_PIECE_PAWN = "Pawn"
CHESS_PIECE_NONE = ""

STARTING_INVENTORY = "starting_inventory"

######################
# ITEM KEY CONSTANTS #
######################

# This corresponds to the index of the item in the item list in the game itself.
ITEM_ELEMENT_INDEX_KEY = "item_element_index"
# Key of the item ID in the item data table.
ITEM_ID_KEY = "item_id"
# Key of the item's classification in the item data table.
ITEM_ITEM_CLASSIFICATION_KEY = "item_classification"

##################
# ITEM CONSTANTS #
##################

# Used to denote that no index exists in the main item list.
NO_ITEM_ELEMENT_INDEX = -1

##########################
# LOCATION KEY CONSTANTS #
##########################

LOCATION_ID_KEY = "location_id"

LOCATION_RULE_SIMPLE_COMMON = "rule_simple_common"
LOCATION_RULE_SIMPLE_RARE = "rule_simple_rare"
LOCATION_RULE_COMPLEX = "rule_complex"
LOCATION_RULE_EXTREME = "rule_extreme"

LOCATION_ROOM_KEY = "location_room"
LOCATION_ITEM_KEY = "location_item"
LOCATION_SANITY_TYPE_KEY = "sanity_type"

LOCATION_SHOP_COST = "location_shop_cost"

#####################
# CONTROL CONSTANTS #
#####################

# Enable room logic, when set to true, allows the rooms to be loaded into the world as items to be found.
# When false, "all rooms" will be available to the player "at the start"
ENABLE_ROOM_LOGIC = True

########################
# ROOM LOGIC POSITIONS #
########################

# Advance means going up that associated edge.
# Retreat means going down that edge.
# Edge creep means going up OR down that edge.
# Edge Pierce means going INTO the edge from non-edge.
# STANDALONE ARRAY (Outer Room)
# Tier:  ~~Center Tier 1 is ranks 2-3 Center Tier 2 is 4-6 Center Tier 3 is 7-8 (Tier does not matter for Corner or Front.)~~ -outdated info
# Front Is Rank 1
# Back Is Rank 9
# Gems is Requires Gems
# North Pierce - Rank 9 from rank 8
# South Pierce - Rank 1 from Rank 2
# Frontback - Rare Front
#


ROOM_PICK_POSITION_CENTER_TIER_1 = "CENTER - Tier 1"
ROOM_PICK_POSITION_CENTER_TIER_1_GEMS = "CENTER - Tier 1 G"
ROOM_PICK_POSITION_CENTER_FOUNDATION = "CENTER - Foundation"
ROOM_PICK_POSITION_CENTER_TIER_2 = "CENTER - Tier 2"
ROOM_PICK_POSITION_CENTER_TIER_2_GEMS = "CENTER - Tier 2 G"
ROOM_PICK_POSITION_CENTER_TIER_3 = "CENTER - Tier 3"
ROOM_PICK_POSITION_CENTER_TIER_3_GEMS = "CENTER - Tier 3 G"
ROOM_PICK_POSITION_CENTER_RARE = "Center Rare"
ROOM_PICK_POSITION_CENTER_RARE_GEMS = "Center Rare G"
ROOM_PICK_POSITION_CORNER_RARE = "CORNER - RARE"
ROOM_PICK_POSITION_CORNER_RARE_GEMS = "CORNER - RARE G"
ROOM_PICK_POSITION_CORNER = "CORNER - Tier 1"
ROOM_PICK_POSITION_CORNER_GEMS = "CORNER - Tier 1 G"
ROOM_PICK_POSITION_EDGE_ADVANCE_EAST_WING_GEMS = "EDGE ADVANCE EASTWING - G"
ROOM_PICK_POSITION_EDGE_ADVANCE_WEST_WING_GEMS = "EDGE ADVANCE WESTWING - G"
ROOM_PICK_POSITION_EDGE_RETREAT_EAST_WING_GEMS = "EDGE RETREAT EASTWING - G"
ROOM_PICK_POSITION_EDGE_RETREAT_WEST_WING_GEMS = "EDGE RETREAT WESTWING - G"
ROOM_PICK_POSITION_EDGE_CREEP_RARE = "EDGECREEP - RARE"
ROOM_PICK_POSITION_EDGE_CREEP_RARE_GEMS = "EDGECREEP - RARE G"
ROOM_PICK_POSITION_EDGE_CREEP_EAST = "EDGECREEP EAST"
ROOM_PICK_POSITION_EDGE_CREEP_WEST = "EDGECREEP WEST"
ROOM_PICK_POSITION_EDGE_PIERCE_EAST = "EDGEPIERCE EAST"
ROOM_PICK_POSITION_EDGE_PIERCE_WEST = "EDGEPIERCE WEST"
ROOM_PICK_POSITION_EDGE_PIERCE_GEMS = "EDGEPIERCE G"
ROOM_PICK_POSITION_EDGE_PIERCE_RARE = "EDGEPIERCE - RARE"
ROOM_PICK_POSITION_EDGE_PIERCE_RARE_GEMS = "EDGEPIERCE - RARE G"
ROOM_PICK_POSITION_FRONT = "FRONT - Tier 1"
ROOM_PICK_POSITION_FRONT_GEMS = "FRONT - Tier 1 G"
ROOM_PICK_POSITION_FRONT_BACK_RARE = "FRONTBACK - RARE"
ROOM_PICK_POSITION_FRONT_BACK_RARE_GEMS = "FRONTBACK G - RARE"
ROOM_PICK_POSITION_NORTH_PIERCE = "NORTH PIERCE"
ROOM_PICK_POSITION_NORTH_PIERCE_GEMS = "NORTH PIERCE G"
ROOM_PICK_POSITION_SOUTH_PIERCE = "SOUTH PIERCE"
ROOM_PICK_POSITION_STANDALONE = "STANDALONE ARRAY"
ROOM_PICK_POSITION_STANDALONE_FULL = "STANDALONE ARRAY FULL"
ROOM_PICK_POSITION_ANTECHAMBER = "ANTECHAMBER"
ROOM_PICK_POSITION_ROOM_8 = "ROOM 8"
ROOM_PICK_POSITION_GARAGE = "GARAGE"
ROOM_PICK_POSITION_SECRET_GARDEN = "SECRET GARDEN"

#################################
# TRADING POST LOOKUP CONSTANTS #
#################################

TRADING_POST_GIVE = "GIVE"
TRADING_POST_RECEIVE = "RECEIVE"

##################
# DARE CONSTANTS #
##################

DARE_CAN_REACH_RULE = "Can Reach Rule"
DARE_IS_POSSIBLE_RULE = "Is Possible Rule"

#########################
# REGION NAME CONSTANTS #
#########################

RESERVOIR_FOUNTAIN_SIDE = "Reservoir Fountain Side"
CAMPSITE = "Campsite"
THE_UNDERPASS = "The Underpass"
ARIES_COURT = "Aries Court"
ARCH_ARIES_SANCTUM = "Arch Aries Sanctum"
CORARICA_SANCTUM = "Corarica Sanctum"
ERAJA_SANCTUM = "Eraja Sanctum"
FENN_ARIES_SANCTUM = "Fenn Aries Sanctum"
MORA_JAI_SANCTUM = "Mora Jai Sanctum"
ORINDA_ARIES_SANCTUM = "Orinda Aries Sanctum"
VERRA_SANCTUM = "Verra Sanctum"
NUANCE_SANCTUM = "Nuance Sanctum"
SANCTUMS = [ARCH_ARIES_SANCTUM, CORARICA_SANCTUM, ERAJA_SANCTUM, FENN_ARIES_SANCTUM, MORA_JAI_SANCTUM, ORINDA_ARIES_SANCTUM, ORINDA_ARIES_SANCTUM, VERRA_SANCTUM, NUANCE_SANCTUM]
ROTATING_GEAR = "Rotating Gear"
ORINDIAN_RUINS = "Orindian Ruins"
TUNNEL_AREA_PAST_CRATES = "Tunnel Area Past Crates"
BASEMENT = "Basement"
ABANDONED_MINE = "Abandoned Mine"
RESERVOIR_BOTTOM = "Reservoir Bottom"
SAFEHOUSE = "Safehouse"
SEALED_ENTRANCE = "Sealed Entrance"
THE_PRECIPICE = "The Precipice"
TUNNEL_AREA_PAST_SEALED_DOOR = "Tunnel Area Past Sealed Door"
THE_WELL = "The Well"
TUNNEL_AREA_PAST_BASEMENT_KEY_DOOR = "Tunnel Area Past Basement key Door"
CATACOMBS = "Catacombs"
TORCH_CHAMBER = "Torch Chamber"
GEMSTONE_CAVERN = "Gemstone Cavern"
OUTER_ROOM = "Outer Room"
TUNNEL_AREA_ENTRANCE = "Tunnel Area Entrance"
FOUNDATION_ELEVATOR = "Foundation Elevator"
CLOCK_TOWER = "Clock Tower"
PLANETARIUM = "Planetarium"
MECHANARIUM = "Mechanarium"
TOOLSHED = "Toolshed"
SHELTER = "Shelter"
SCHOOLHOUSE = "Schoolhouse"
SHRINE = "Shrine"
WEST_PATH = "West Path"
APPLE_ORCHARD = "Apple Orchard"
BLACKBRIDGE_GROTTO = "Blackbridge Grotto"

#######################
# ROOM NAME CONSTANTS #
#######################

ANTECHAMBER = "Antechamber"
ENTRANCE_HALL = "Entrance Hall"
ROOM_46 = "Room 46"
UTILITY_CLOSET = "Utility Closet"
MAIL_ROOM = "Mail Room"
WINE_CELLAR = "Wine Cellar"
SPARE_ROOM = "Spare Room"
MUSIC_ROOM = "Music Room"
TROPHY_ROOM = "Trophy Room"
SECRET_GARDEN = "Secret Garden"
GIFT_SHOP = "Gift Shop"
THE_ARMORY = "The Armory"
BOILER_ROOM = "Boiler Room"
PUMP_ROOM = "Pump Room"
CLASSROOM = "Classroom"
CLASSROOM_1 = "Classroom 1"
CLASSROOM_2 = "Classroom 2"
CLASSROOM_3 = "Classroom 3"
CLASSROOM_4 = "Classroom 4"
CLASSROOM_5 = "Classroom 5"
CLASSROOM_6 = "Classroom 6"
CLASSROOM_7 = "Classroom 7"
CLASSROOM_8 = "Classroom 8"
CLASSROOM_EXAM = "Classroom Exam"
DOVECOTE = "Dovecote"
THE_KENNEL = "The Kennel"
THE_FOUNDATION = "The Foundation"
ROTUNDA = "Rotunda"
PARLOR = "Parlor"
BILLIARD_ROOM = "Billiard Room"
GALLERY = "Gallery"
ROOM_8 = "Room 8"
CLOSET = "Closet"
WALK_IN_CLOSET = "Walk-In Closet"
ATTIC = "Attic"
STOREROOM = "Storeroom"
NOOK = "Nook"
GARAGE = "Garage"
LOCKER_ROOM = "Locker Room"
DEN = "Den"
BALLROOM = "Ballroom"
PANTRY = "Pantry"
RUMPUS_ROOM = "Rumpus Room"
VAULT = "Vault"
OFFICE = "Office"
DRAWING_ROOM = "Drawing Room"
STUDY = "Study"
LIBRARY = "Library"
CHAMBER_OF_MIRRORS = "Chamber of Mirrors"
THE_POOL = "The Pool"
DRAFTING_STUDIO = "Drafting Studio"
SECURITY = "Security"
WORKSHOP = "Workshop"
LABORATORY = "Laboratory"
SAUNA = "Sauna"
COAT_CHECK = "Coat Check"
FREEZER = "Freezer"
DINING_ROOM = "Dining Room"
OBSERVATORY = "Observatory"
CONFERENCE_ROOM = "Conference Room"
AQUARIUM = "Aquarium"
DORMITORY = "Dormitory"
HOVEL = "Hovel"
BEDROOM = "Bedroom"
BOUDOIR = "Boudoir"
GUEST_BEDROOM = "Guest Bedroom"
NURSERY = "Nursery"
SERVANTS_QUARTERS = "Servant's Quarters"
BUNK_ROOM = "Bunk Room"
HER_LADYSHIPS_CHAMBER = "Her Ladyship's Chamber"
MASTER_BEDROOM = "Master Bedroom"
VESTIBULE = "Vestibule"
TUNNEL = "Tunnel"
HALLWAY = "Hallway"
WEST_WING_HALL = "West Wing Hall"
EAST_WING_HALL = "East Wing Hall"
CORRIDOR = "Corridor"
PASSAGEWAY = "Passageway"
SECRET_PASSAGE = "Secret Passage"
FOYER = "Foyer"
GREAT_HALL = "Great Hall"
SOLARIUM = "Solarium"
CONSERVATORY = "Conservatory"
ROOT_CELLAR = "Root Cellar"
TERRACE = "Terrace"
PATIO = "Patio"
COURTYARD = "Courtyard"
CLOISTER = "Cloister"
VERANDA = "Veranda"
GREENHOUSE = "Greenhouse"
MORNING_ROOM = "Morning Room"
CASINO = "Casino"
TRADING_POST = "Trading Post"
COMMISSARY = "Commissary"
KITCHEN = "Kitchen"
LOCKSMITH = "Locksmith"
SHOWROOM = "Showroom"
LAUNDRY_ROOM = "Laundry Room"
BOOKSHOP = "Bookshop"
LOST_AND_FOUND = "Lost & Found"
CLOSED_EXHIBIT = "Closed Exhibit"
LAVATORY = "Lavatory"
CHAPEL = "Chapel"
MAIDS_CHAMBER = "Maid's Chamber"
ARCHIVES = "Archives"
GYMNASIUM = "Gymnasium"
DARKROOM = "Darkroom"
WEIGHT_ROOM = "Weight Room"
FURNACE = "Furnace"
TREASURE_TROVE = "Treasure Trove"
THRONE_ROOM = "Throne Room"
TOMB = "Tomb"

#######################
# ITEM NAME CONSTANTS #
#######################

KNIGHTS_SHIELD = "KNIGHTS SHIELD"
SLEDGE_HAMMER = "SLEDGE HAMMER"
BROKEN_LEVER = "BROKEN LEVER"
BATTERY_PACK = "BATTERY PACK"
SALT_SHAKER = "SALT SHAKER"
POWER_HAMMER = "Power Hammer"
BASEMENT_KEY = "BASEMENT KEY"
CAR_KEYS = "CAR KEYS"
UPGRADE_DISK_COMMISSARY = "UPGRADE DISK COMMISSARY"
UPGRADE_DISK_OFFICE = "UPGRADE DISK OFFICE"
UPGRADE_DISK_GARAGE = "UPGRADE DISK GARAGE"
UPGRADE_DISK_FOUNDATION = "UPGRADE DISK FOUNDATION"
UPGRADE_DISK_GREAT_HALL = "UPGRADE DISK GREAT HALL"
UPGRADE_DISK_MORNING_ROOM = "UPGRADE DISK MORNING ROOM"
UPGRADE_DISK_HER_LADYSHIPS_CHAMBER = "UPGRADE DISK HER LADYSHIPS CHAMBER"
UPGRADE_DISK_VAULT = "UPGRADE DISK VAULT"
UPGRADE_DISK_ARCHIVES = "UPGRADE DISK ARCHIVES"
UPGRADE_DISK_FREEZER = "UPGRADE DISK FREEZER"
UPGRADE_DISK_TOMB = "UPGRADE DISK TOMB"
UPGRADE_DISK_LOST_AND_FOUND = "UPGRADE DISK LOST AND FOUND"
UPGRADE_DISK_MECHANARIUM = "UPGRADE DISK MECHANARIUM"
UPGRADE_DISK_ABANDONED_MINE = "UPGRADE DISK ABANDONED MINE"
UPGRADE_DISK_TRADING_POST_TRADE = "UPGRADE DISK TRADING POST TRADE"
UPGRADE_DISK_TRADING_POST_DYNAMITE = "UPGRADE DISK TRADING POST DYNAMITE"
SANCTUM_KEY_ANTECHAMBER = "SANCTUM KEY ANTECHAMBER"
SANCTUM_KEY_VAULT = "SANCTUM KEY VAULT"
SANCTUM_KEY_CLOCK_TOWER = "SANCTUM KEY CLOCK TOWER"
SANCTUM_KEY_RESERVOIR = "SANCTUM KEY RESERVOIR"
SANCTUM_KEY_THRONE_ROOM = "SANCTUM KEY THRONE ROOM"
SANCTUM_KEY_SAFEHOUSE = "SANCTUM KEY SAFEHOUSE"
SANCTUM_KEY_MUSIC_ROOM = "SANCTUM KEY MUSIC ROOM"
SANCTUM_KEY_MECHANARIUM = "SANCTUM KEY MECHANARIUM"
KEYCARD = "KEYCARD"
SILVER_KEY = "SILVER KEY"
KEY_8 = "KEY 8"
VAULT_KEY_149 = "VAULT KEY 149"
VAULT_KEY_233 = "VAULT KEY 233"
VAULT_KEY_304 = "VAULT KEY 304"
VAULT_KEY_370 = "VAULT KEY 370"
DIARY_KEY = "DIARY KEY"
CABINET_KEY_1 = "CABINET KEY 1"
CABINET_KEY_2 = "CABINET KEY 2"
CABINET_KEY_3 = "CABINET KEY 3"
PRISM_KEY_0 = "PRISM KEY_0"
KEY_OF_ARIES = "KEY of Aries"
SECRET_GARDEN_KEY = "SECRET GARDEN KEY"
MICROCHIP_1 = "MICROCHIP 1"
MICROCHIP_2 = "MICROCHIP 2"
MICROCHIP_3 = "MICROCHIP 3"
CHRONOGRAPH = "CHRONOGRAPH"
EMERALD_BRACELET = "EMERALD BRACELET"
MASTER_KEY = "MASTER KEY"
MOON_PENDANT = "MOON PENDANT"
ORNATE_COMPASS = "ORNATE COMPASS"
SILVER_SPOON = "SILVER SPOON"
MORNING_STAR = "MORNING STAR"
THE_AXE = "THE AXE"
TORCH = "TORCH"
MAGNIFYING_GLASS = "MAGNIFYING GLASS"
METAL_DETECTOR = "METAL DETECTOR"
SHOVEL = "SHOVEL"
TELESCOPE = "TELESCOPE"
RUNNING_SHOES = "RUNNING SHOES"
SLEEPING_MASK = "SLEEPING MASK"
COIN_PURSE = "COIN PURSE"
COUPON_BOOK = "COUPON BOOK"
LOCK_PICK_KIT = "LOCK PICK KIT"
LUCKY_RABBITS_FOOT = "LUCKY RABBIT'S FOOT"
TREASURE_MAP = "TREASURE MAP"
STOPWATCH = "STOPWATCH"
REPELLENT = "REPELLENT"
WATERING_CAN = "WATERING CAN"
HALL_PASS = "HALL PASS"
LUNCH_BOX = "LUNCH BOX"
CURSED_EFFIGY = "CURSED EFFIGY"
CROWN = "CROWN"
PAPER_CROWN = "PAPER CROWN"
REPELLANT = "REPELLANT"
ROYAL_SCEPTER = "ROYAL SCEPTER"
GEAR_WRENCH = "GEAR WRENCH"
COMPASS = "COMPASS"
BURNING_GLASS = "Burning Glass"
DETECTOR_SHOVEL = "Detector Shovel"
DOWSING_ROD = "Dowsing Rod"
ELECTROMAGNET = "Electromagnet"
JACK_HAMMER = "Jack Hammer"
LUCKY_PURSE = "Lucky Purse"
PICK_SOUND_AMPLIFIER = "Pick Sound Amplifier"
IVORY_DICE = "IVORY DICE"
ALLOWANCE_TOKENS = "ALLOWANCE TOKENS"
CUPCAKE_MESH = "CUPCAKE MESH"
MT_HOLLY_TEE = "Mt. Holly Tee"
GIFT_SHOP_LUNCH_BOX = "Lunch Box"
SWIM_TRUNKS = "Swim Trunks"
SWIM_BIRD_PLUSHIE = "Swim Bird Plushie"
BLUE_TENTS = "Blue Tents"
CURSED_COFFERS = "Cursed Coffers"
HISTORY_OF_ORINDIA_1ST_ED = "History of Orindia (1st ed.)"
A_NEW_CLUE = "A New Clue"
THE_CURSE_OF_BLACK_BRIDGE = "The Curse of Black Bridge"
REALM_AND_RUNE = "Realm & Rune"
DRAFTING_STRATEGY_ARCHITECTURAL_DIGEST_VOL_4 = "Drafting Strategy: Architectural Digest Vol. 4"
DRAFTING_STRATEGY_ARCHITECTURAL_DIGEST_VOL_5 = "Drafting Strategy: Architectural Digest Vol. 5"
GEMSTONE_CAVERNS = "Gemstone Caverns"
SATELLITE_DISH = "Satellite Dish"
WEST_GATE_PATH = "West Gate Path"
WIND_UP_KEY = "Wind-up Key"

#########################
# FILLER ITEM CONSTANTS #
#########################

ONE_ALLOWANCE = "1 Allowance"
TWO_ALLOWANCE = "2 Allowance"
ONE_GOLD = "1 Gold"
TWO_GOLD = "2 Gold"
FIVE_GOLD = "5 Gold"
ONE_DICE = "1 Dice"
TWO_DICE = "2 Dice"
FOUR_DICE = "4 Dice"
ONE_GEMS = "1 Gems"
TWO_GEMS = "2 Gems"
ONE_KEYS = "1 Keys"
TWO_KEYS = "2 Keys"
THREE_KEYS = "3 Keys"
ONE_STEPS = "1 Steps"
TWO_STEPS = "2 Steps"
FIVE_STEPS = "5 Steps"
ONE_PERMANENT_DICE = "1 Permanent Dice"
TWO_PERMANENT_DICE = "2 Permanent Dice"
ONE_PERMANENT_GEMS = "1 Permanent Gems"
TWO_PERMANENT_GEMS = "2 Permanent Gems"
ONE_PERMANENT_KEYS = "1 Permanent Keys"
TWO_PERMANENT_KEYS = "2 Permanent Keys"
ONE_PERMANENT_LUCK = "1 Permanent Luck"
TWO_PERMANENT_LUCK = "2 Permanent Luck"
ONE_PERMANENT_STEPS = "1 Permanent Steps"
TWO_PERMANENT_STEPS = "2 Permanent Steps"
FIVE_PERMANENT_STEPS = "5 Permanent Steps"
TEN_PERMANENT_STEPS = "10 Permanent Steps"
ONE_STARS = "1 Stars"
TWO_STARS = "2 Stars"
FIVE_STARS = "5 Stars"
TRAP_FREEZE_ITEMS = "Trap Freeze Items"
TRAP_TAKE_STEPS_1 = "Trap Take Steps 1"
TRAP_TAKE_STEPS_2 = "Trap Take Steps 2"
TRAP_TAKE_STEPS_5 = "Trap Take Steps 5"
TRAP_SET_STEPS_1 = "Trap Set Steps 1"
TRAP_SET_STEPS_10 = "Trap Set Steps 10"
TRAP_LOSE_ITEM = "Trap Lose Item"
TRAP_LOSE_STARS_1 = "Trap Lose Stars 1"
TRAP_LOSE_STARS_2 = "Trap Lose Stars 2"
TRAP_LOSE_STARS_5 = "Trap Lose Stars 5"
TRAP_END_DAY = "Trap End Day"
TRAP_ALZARA = "Trap Alzara"
DUG_UP_NOTHING = "Dug Up Nothing"
PROGRESSIVE_CLASSROOM = "Progressive Classroom"

###################
# OTHER CONSTANTS #
###################

BLUE_PRINCE_GAME_NAME = "Blue Prince"
FREIGHT_MAIL = "Freight Mail"
SPARE_FOYER = "Spare Foyer"
SPARE_HALL = "Spare Hall"
SPARE_PATIO = "Spare Patio"
SPARE_GREENROOM = "Spare Greenroom"
HER_LADYSHIPS_SPARE_ROOM = "Her Ladyship's Spare Room"
SPARE_MASTER_BEDROOM = "Spare Master Bedroom"
SPARE_TERRACE = "Spare Terrace"
SPARE_BEDROOM = "Spare Bedroom"
SPARE_SERVANTS_QUARTERS = "Spare Servant's Quarters"
SPARE_FOYER = "Spare Foyer"
SPARE_VERANDA = "Spare Veranda"
ADVANCED_EXPERIMENT = "Advanced Experiment"
SHELTERED_FURNACE = "Sheltered Furnace"

FOUR_WAY_ROOMS = "4-Way Rooms"
T_SHAPED_ROOMS = "T-Shaped Rooms"
STRAIGHT_ROOMS = "Straight Rooms"
CORNER_ROOMS = "Corner Rooms"

FIRST_DRAFT = "First Draft -"
FIRST_DRAFT_BUNK_ROOM = "First Draft - Bunk Room"
FIRST_DRAFT_BUNK_ROOM_2 = "First Draft - Bunk Room 2"

########################
# Item/Location GROUPS #
########################

ITEMS_BY_GROUPS : Dict[str, Set[str]] = {}
LOCATIONS_BY_GROUPS : Dict[str, Set[str]] = {}
