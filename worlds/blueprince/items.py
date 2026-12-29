from __future__ import annotations

from typing import TYPE_CHECKING

from .room_min_pieces import ENTRANCE_HALL_DRAFTABLE

from .data_rooms import rooms, core_rooms, classrooms
from .data_items import *
from .constants import *
from . import data_rooms, utils

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import BluePrinceWorld

ITEM_NAME_TO_ID = (
    {
        # Special Items
        WIND_UP_KEY: 1024,
        #
        # Extra "Stuff" Items
        #
        ONE_ALLOWANCE: 10101,
        TWO_ALLOWANCE: 10102,
        #
        ONE_GOLD: 10201,
        TWO_GOLD: 10202,
        FIVE_GOLD: 10203,
        #
        ONE_DICE: 10301,
        TWO_DICE: 10302,
        FOUR_DICE: 10303,
        #
        ONE_GEMS: 10501,
        TWO_GEMS: 10502,
        #
        ONE_KEYS: 10601,
        TWO_KEYS: 10602,
        THREE_KEYS: 10603,
        #
        ONE_STEPS: 10701,
        TWO_STEPS: 10702,
        FIVE_STEPS: 10703,
        #
        ONE_PERMANENT_DICE: 10801,
        TWO_PERMANENT_DICE: 10802,
        #
        ONE_PERMANENT_GEMS: 10901,
        TWO_PERMANENT_GEMS: 10902,
        #
        ONE_PERMANENT_KEYS: 11001,
        TWO_PERMANENT_KEYS: 11002,
        #
        ONE_PERMANENT_LUCK: 11101,
        TWO_PERMANENT_LUCK: 11102,
        #
        ONE_PERMANENT_STEPS: 11201,
        TWO_PERMANENT_STEPS: 11202,
        FIVE_PERMANENT_STEPS: 11203,
        TEN_PERMANENT_STEPS: 11204,
        #
        ONE_STARS: 11301,
        TWO_STARS: 11302,
        FIVE_STARS: 11303,
        #
        # Traps
        #
        TRAP_FREEZE_ITEMS: 40101,
        #
        TRAP_TAKE_STEPS_1: 40201,
        TRAP_TAKE_STEPS_2: 40202,
        TRAP_TAKE_STEPS_5: 40203,
        #
        TRAP_SET_STEPS_1: 41201,
        TRAP_SET_STEPS_10: 41202,
        #
        TRAP_LOSE_ITEM: 40301,
        #
        TRAP_LOSE_STARS_1: 40401,
        TRAP_LOSE_STARS_2: 40402,
        TRAP_LOSE_STARS_5: 40405,
        #
        TRAP_END_DAY: 40501,
        #
        TRAP_ALZARA: 40601,
        #
        # Trash Item from digging. Client may interpret this freely as any of the "trash" items
        #
        DUG_UP_NOTHING: 50000,
        #
        # Progressive Classroom
        #
        PROGRESSIVE_CLASSROOM: 60000,
    }
    | {k: v[ROOM_ITEM_ID_KEY] * 100_000 for k, v in rooms.items()}
    | {k: v[ITEM_ID_KEY] * 1_000_000 for k, v in all_items.items()}
)


DEFAULT_ITEM_CLASSIFICATIONS = (
    {
        # Special Items
        WIND_UP_KEY: ItemClassification.progression,
        #
        # Extra "Stuff" Items
        #
        ONE_ALLOWANCE: ItemClassification.filler,
        TWO_ALLOWANCE: ItemClassification.filler,
        #
        ONE_GOLD: ItemClassification.filler,
        TWO_GOLD: ItemClassification.filler,
        FIVE_GOLD: ItemClassification.filler,
        #
        ONE_DICE: ItemClassification.filler,
        TWO_DICE: ItemClassification.filler,
        FOUR_DICE: ItemClassification.filler,
        #
        ONE_GEMS: ItemClassification.filler,
        TWO_GEMS: ItemClassification.filler,
        #
        ONE_KEYS: ItemClassification.filler,
        TWO_KEYS: ItemClassification.filler,
        THREE_KEYS: ItemClassification.filler,
        #
        ONE_STEPS: ItemClassification.filler,
        TWO_STEPS: ItemClassification.filler,
        FIVE_STEPS: ItemClassification.filler,
        #
        ONE_PERMANENT_DICE: ItemClassification.filler,
        TWO_PERMANENT_DICE: ItemClassification.filler,
        #
        ONE_PERMANENT_GEMS: ItemClassification.filler,
        TWO_PERMANENT_GEMS: ItemClassification.filler,
        #
        ONE_PERMANENT_KEYS: ItemClassification.filler,
        TWO_PERMANENT_KEYS: ItemClassification.filler,
        #
        ONE_PERMANENT_LUCK: ItemClassification.filler,
        TWO_PERMANENT_LUCK: ItemClassification.filler,
        #
        ONE_PERMANENT_STEPS: ItemClassification.filler,
        TWO_PERMANENT_STEPS: ItemClassification.filler,
        FIVE_PERMANENT_STEPS: ItemClassification.filler,
        TEN_PERMANENT_STEPS: ItemClassification.filler,
        #
        ONE_STARS: ItemClassification.filler,
        TWO_STARS: ItemClassification.filler,
        FIVE_STARS: ItemClassification.filler,
        #
        # Traps
        #
        TRAP_FREEZE_ITEMS: ItemClassification.trap,
        #
        TRAP_TAKE_STEPS_1: ItemClassification.trap,
        TRAP_TAKE_STEPS_2: ItemClassification.trap,
        TRAP_TAKE_STEPS_5: ItemClassification.trap,
        #
        TRAP_SET_STEPS_1: ItemClassification.trap,
        TRAP_SET_STEPS_10: ItemClassification.trap,
        #
        TRAP_LOSE_ITEM: ItemClassification.trap,
        #
        TRAP_LOSE_STARS_1: ItemClassification.trap,
        TRAP_LOSE_STARS_2: ItemClassification.trap,
        TRAP_LOSE_STARS_5: ItemClassification.trap,
        #
        TRAP_ALZARA: ItemClassification.trap,
        #
        TRAP_END_DAY: ItemClassification.trap,
        #
        # Trash Item from digging. Client may interpret this freely as any of the "trash" items
        #
        DUG_UP_NOTHING: ItemClassification.filler,
        #
        # Progressive Classroom
        #
        PROGRESSIVE_CLASSROOM: ItemClassification.progression,
    }
    | {k: v[ROOM_ITEM_CLASSIFICATION_KEY] for k, v in rooms.items()}
    | {k: v[ROOM_ITEM_CLASSIFICATION_KEY] for k, v in all_items.items()}
)


class BluePrinceItem(Item):
    game = "Blue Prince"


def get_random_filler_item_name(world: BluePrinceWorld) -> str:

    if world.random.randint(0, 99) < world.options.trap_percentage:

        choice = world.random.choices(
            list(world.options.trap_type_distribution.value.keys()),
            list(world.options.trap_type_distribution.value.values()),
        )[0]

        count = world.random.randint(0, 99)

        match choice:
            case "freeze_traps":
                return TRAP_FREEZE_ITEMS

            case "step_traps_1":
                return TRAP_TAKE_STEPS_1
            case "step_traps_2":
                return TRAP_TAKE_STEPS_2
            case "step_traps_5":
                return TRAP_TAKE_STEPS_5

            case "step_traps_set_to_1":
                return TRAP_SET_STEPS_1
            case "step_traps_set_to_10":
                return TRAP_SET_STEPS_10

            case "star_traps_1":
                return TRAP_LOSE_STARS_1
            case "star_traps_2":
                return TRAP_LOSE_STARS_2
            case "star_traps_5":
                return TRAP_LOSE_STARS_5

            case "item_traps":
                return TRAP_LOSE_ITEM

            case "eod_traps":
                return TRAP_END_DAY

            case "alzara_traps":
                return TRAP_ALZARA

            case "step_traps":
                if count < 20:
                    return TRAP_TAKE_STEPS_5
                elif count < 60:
                    return TRAP_TAKE_STEPS_2
                else:
                    return TRAP_TAKE_STEPS_1
            case "star_traps":
                if count < 20:
                    return TRAP_LOSE_STARS_5
                elif count < 60:
                    return TRAP_LOSE_STARS_2
                else:
                    return TRAP_LOSE_STARS_1
    else:
        choice = world.random.choices(
            list(world.options.filler_item_distribution.value.keys()),
            list(world.options.filler_item_distribution.value.values())
        )[0]

        count = world.random.randint(0, 99)

        match choice:
            case "1_allowance":
                return ONE_ALLOWANCE
            case "2_allowance":
                return TWO_ALLOWANCE
            case "1_gold":
                return ONE_GOLD
            case "2_gold":
                return TWO_GOLD
            case "5_gold":
                return FIVE_GOLD
            case "1_dice":
                return ONE_DICE
            case "2_dice":
                return TWO_DICE
            case "4_dice":
                return FOUR_DICE
            case "1_gems":
                return ONE_GEMS
            case "2_gems":
                return TWO_GEMS
            case "1_keys":
                return ONE_KEYS
            case "2_keys":
                return TWO_KEYS
            case "3_keys":
                return THREE_KEYS
            case "1_stars":
                return ONE_STARS
            case "2_stars":
                return TWO_STARS
            case "5_stars":
                return FIVE_STARS

            case "1_permanent_dice":
                return ONE_PERMANENT_DICE
            case "2_permanent_dice":
                return TWO_PERMANENT_DICE
            case "1_permanent_gems":
                return ONE_PERMANENT_GEMS
            case "2_permanent_gems":
                return TWO_PERMANENT_GEMS
            case "1_permanent_keys":
                return ONE_PERMANENT_KEYS
            case "2_permanent_keys":
                return TWO_PERMANENT_KEYS
            case "1_permanent_luck":
                return ONE_PERMANENT_LUCK
            case "2_permanent_luck":
                return TWO_PERMANENT_LUCK
            case "5_permanent_steps":
                return FIVE_PERMANENT_STEPS
            case "10_permanent_steps":
                return TEN_PERMANENT_STEPS
            case "1_permanent_dice":
                return ONE_PERMANENT_DICE
            case "2_permanent_dice":
                return TWO_PERMANENT_DICE
            case "1_permanent_gems":
                return ONE_PERMANENT_GEMS
            case "2_permanent_gems":
                return TWO_PERMANENT_GEMS
            case "1_permanent_keys":
                return ONE_PERMANENT_KEYS
            case "2_permanent_keys":
                return TWO_PERMANENT_KEYS
            case "1_permanent_luck":
                return ONE_PERMANENT_LUCK
            case "2_permanent_luck":
                return TWO_PERMANENT_LUCK
            case "5_permanent_steps":
                return FIVE_PERMANENT_STEPS
            case "10_permanent_steps":
                return TEN_PERMANENT_STEPS

            case "1_steps":
                return ONE_STEPS
            case "2_steps":
                return TWO_STEPS
            case "5_steps":
                return FIVE_STEPS
            case "1_steps":
                return ONE_STEPS
            case "2_steps":
                return TWO_STEPS
            case "5_steps":
                return FIVE_STEPS
            case "nothing":
                return DUG_UP_NOTHING

            case "allowance":
                if count < 20:
                    return TWO_ALLOWANCE
                else:
                    return ONE_ALLOWANCE

            case "gold":
                if count < 20:
                    return FIVE_GOLD
                elif count < 60:
                    return TWO_GOLD
                else:
                    return ONE_GOLD

            case "dice":
                if count < 10:
                    return FOUR_DICE
                elif count < 40:
                    return TWO_DICE
                else:
                    return ONE_DICE

            case "gems":
                if count < 30:
                    return TWO_GEMS
                else:
                    return ONE_GEMS
            case "keys":

                if count < 10:
                    return THREE_KEYS
                elif count < 30:
                    return TWO_KEYS
                else:
                    return ONE_KEYS

            case "stars":
                if count < 20:
                    return FIVE_STARS
                elif count < 60:
                    return TWO_STARS
                else:
                    return ONE_STARS

            case "permanent_dice":
                if count < 20:
                    return TWO_PERMANENT_DICE
                else:
                    return ONE_PERMANENT_DICE

            case "permanent_gems":
                if count < 20:
                    return TWO_PERMANENT_GEMS
                else:
                    return ONE_PERMANENT_GEMS

            case "permanent_keys":
                if count < 20:
                    return TWO_PERMANENT_KEYS
                else:
                    return ONE_PERMANENT_KEYS

            case "permanent_luck":
                if count < 20:
                    return TWO_PERMANENT_LUCK
                else:
                    return ONE_PERMANENT_LUCK

            case "permanent_steps":
                if count < 20:
                    return TEN_PERMANENT_STEPS
                else:
                    return FIVE_PERMANENT_STEPS

            case "steps":
                if count < 20:
                    return FIVE_STEPS
                elif count < 60:
                    return TWO_STEPS
                else:
                    return ONE_STEPS

    return "Dug Up Nothing"


def create_item_with_correct_classification(world: BluePrinceWorld, name: str) -> BluePrinceItem:
    if name == world.glitches_item_name:
        return BluePrinceItem(name, ItemClassification.progression, None, world.player)
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return BluePrinceItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_static_tracker_items(world: BluePrinceWorld) -> list[BluePrinceItem]:
    static_items: list[BluePrinceItem] = []
    for name in ["Entrance Hall", "Antechamber", "Room 46", "Bookshop"]:
        static_items.append(BluePrinceItem(name, ItemClassification.progression, None, world.player))
    
    return static_items

# Create the items For the world
def create_all_items(world: BluePrinceWorld) -> None:

    is_fake = getattr(world.multiworld, "generation_is_fake",False)

    itempool: list[Item] = []
    to_precollect: list[Item] = []

    exclude = list(world.multiworld.precollected_items[world.player])

    static_items = create_static_tracker_items(world)
    if is_fake:
        itempool += static_items
    else:
        to_precollect += static_items

    standard_item_list = [world.create_item(k) for k in other_items]
    if world.options.standard_item_sanity:
        itempool += standard_item_list
    else:
        to_precollect += standard_item_list

    workshop_item_list = [world.create_item(k) for k in workshop_items]
    if world.options.workshop_sanity:
        itempool += workshop_item_list
    else:
        to_precollect += workshop_item_list

    upgrade_disk_item_list = [world.create_item(k) for k in upgrade_disks]
    if world.options.upgrade_disk_sanity:
        itempool += upgrade_disk_item_list

    key_item_list = [world.create_item(k) for k in keys if (k not in [BASEMENT_KEY] or world.options.goal_type.value > 0)
                                                            and (k not in sanctum_keys or world.options.goal_type.value > 1) 
                                                            and (k not in [KEY_OF_ARIES] or world.options.goal_type.value > 2)]
    if world.options.key_sanity:
        itempool += key_item_list
    else:
        to_precollect += [k for k in key_item_list if LOCATION_ITEM_KEY not in keys[k.name] or keys[k.name][LOCATION_ITEM_KEY] == STARTING_INVENTORY]

    special_shop_item_list = [world.create_item(k) for k in shop_items if k not in gift_shop_items]
    if world.options.special_shop_sanity:
        itempool += special_shop_item_list

    giftshop_item_list = [world.create_item(k) for k in gift_shop_items]
    if world.options.special_shop_sanity and world.options.goal_type.value > 1: # Only if Goal is past room 46
        itempool += giftshop_item_list
    elif world.options.goal_type.value > 1:
        to_precollect += giftshop_item_list

    data_rooms.progressive_classroom = [world.create_item("Progressive Classroom") for _ in range(9)]

    room_item_list = [world.create_item(room) for room in rooms if room not in core_rooms and room not in [SECRET_GARDEN, ROOM_8, BOOKSHOP] and room not in classrooms]
    if world.options.room_draft_sanity:
        if not is_fake:
            valid_rooms = [room for room in room_item_list 
                                                        if ROOM_PICK_POSITIONS_KEY in rooms[room.name] 
                                                        and (set(rooms[room.name][ROOM_PICK_POSITIONS_KEY]) & ENTRANCE_HALL_DRAFTABLE) 
                                                        and room.name not in [SAUNA, PUMP_ROOM, CLOSET]
                                                        and not (room.name in [TREASURE_TROVE, GIFT_SHOP] and world.options.goal_type.value <= 1)
                                                        and not (world.options.trophy_sanity == False and world.options.goal_type.value <= 1 and room.name == TROPHY_ROOM)
                                                        and not (world.options.throne_room_prominence.value == 2 and room.name == THRONE_ROOM)]
            world.starting_rooms = world.random.sample(valid_rooms,
                k=world.options.starting_room_amount.value,
            )
            world.starting_rooms += [r for r in room_item_list if r.name == CLOSET]
            itempool += [room for room in room_item_list if room not in world.starting_rooms 
                        and not (room.name in [TREASURE_TROVE, GIFT_SHOP] and world.options.goal_type.value <= 1)
                        and not (world.options.trophy_sanity == False and world.options.goal_type.value <= 1 and room.name == TROPHY_ROOM)]
            to_precollect += world.starting_rooms
        else:
            itempool += list(room_item_list)
    else:
        # Precollects all room items, except for those that should be at their in-game locations, which are handled in locations.py
        to_precollect += [room for room in room_item_list if (NONSANITY_LOCATION_KEY not in rooms[room.name] 
                                                              or rooms[room.name][NONSANITY_LOCATION_KEY] == STARTING_INVENTORY) 
                                                              and not (room.name in [TREASURE_TROVE, GIFT_SHOP] and world.options.goal_type.value <= 1)
                                                              and not (world.options.trophy_sanity == False and world.options.goal_type.value <=1  and room.name == TROPHY_ROOM)]

    if world.options.room_draft_sanity:
        n = len([room for room in world.starting_rooms if room in data_rooms.progressive_classroom])
        itempool += data_rooms.progressive_classroom[n:]
    else:
        to_precollect += data_rooms.progressive_classroom

    permanent_additions = [world.create_item(k) for k in permanent_unlocks]
    itempool += permanent_additions

    # remove anything that isn't implemented yet
    for item in to_precollect.copy():
        if (not is_implemented(item.name, world) or
            (MIN_GOAL in all_items.get(item.name, {}) and not utils.is_at_least_goal(all_items[item.name][MIN_GOAL], world)) or
            (OPTIONS_REQUIREMENT in all_items.get(item.name, {}) and not utils.meets_options_requirement(all_items[item.name][OPTIONS_REQUIREMENT], world))):
            
            to_precollect.remove(item)
    
    for item in itempool.copy():
        if (not is_implemented(item.name, world) or
            (MIN_GOAL in all_items.get(item.name, {}) and not utils.is_at_least_goal(all_items[item.name][MIN_GOAL], world)) or
            (OPTIONS_REQUIREMENT in all_items.get(item.name, {}) and not utils.meets_options_requirement(all_items[item.name][OPTIONS_REQUIREMENT], world))):
            
            itempool.remove(item)

    # remove any items that are in starting inventory
    for item in to_precollect.copy():
        if item in exclude:
            exclude.remove(item)
        else:
            world.push_precollected(item)

    for item in itempool.copy():
        if item in exclude:
            exclude.remove(item)
            itempool.remove(item)

    #
    # Add Filler Stuff
    #

    # Get Number of Existing Items.
    number_of_items = len(itempool)

    # Get number of unfilled locations.
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    # Determine Number Of Filler Items To Create
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # Append Filler Items To Item Pool
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    # Add Itempool to world itempool
    world.multiworld.itempool += itempool

def is_implemented(item_name: str, world: BluePrinceWorld) -> bool:
    if world.options.dev_testing:
        return True
    if item_name in all_items:
        if IMPLEMENTATION_STATUS not in all_items[item_name]:
            return True
        return all_items[item_name][IMPLEMENTATION_STATUS] == IMPLEMENTED
    
    elif item_name in rooms:
        if IMPLEMENTATION_STATUS not in rooms[item_name]:
            return True
        return rooms[item_name][IMPLEMENTATION_STATUS] == IMPLEMENTED
    
    return True