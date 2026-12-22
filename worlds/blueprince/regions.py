from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import CollectionState, Entrance, Region
from rule_builder.rules import *
from .options import ThroneRoomProminence, TrophySanity

from .data_rooms import rooms, core_rooms, classrooms, room_layout_lists
from .data_items import sanctum_keys
from .constants import *
from .room_min_pieces import *
from .dares import can_reach_with_dares
from .rules import *

if TYPE_CHECKING:
    from .world import BluePrinceWorld

def create_and_connect_regions(world: BluePrinceWorld) -> None:
    world.explicit_indirect_conditions = False
    ##################
    # CREATE REGIONS #
    ##################

    # (area off the 9'oclock of the gear on the underground map.)
    abandoned_mine = Region(ABANDONED_MINE, world.player, world.multiworld)

    # Area to the left of the reservoir not past minecart on map.
    excavation_tunnel = Region("Excavation Tunnel", world.player, world.multiworld)

    basement = Region(BASEMENT, world.player, world.multiworld)
    catacombs = Region(CATACOMBS, world.player, world.multiworld)
    inner_sanctum = Region("Inner Sanctum", world.player, world.multiworld)
    orinda_aries_sanctum = Region(ORINDA_ARIES_SANCTUM, world.player, world.multiworld)
    fenn_aries_sanctum = Region(FENN_ARIES_SANCTUM, world.player, world.multiworld)
    arch_aries_sanctum = Region(ARCH_ARIES_SANCTUM, world.player, world.multiworld)
    eraja_sanctum = Region(ERAJA_SANCTUM, world.player, world.multiworld)
    corarica_sanctum = Region(CORARICA_SANCTUM, world.player, world.multiworld)
    mora_jai_sanctum = Region(MORA_JAI_SANCTUM, world.player, world.multiworld)
    verra_sanctum = Region(VERRA_SANCTUM, world.player, world.multiworld)
    nuance_sanctum = Region(NUANCE_SANCTUM, world.player, world.multiworld)
    sanctums = [Region(f"Sanctum {i+1}", world.player, world.multiworld) for i in range(8)]

    the_precipice = Region(THE_PRECIPICE, world.player, world.multiworld)
    reservoir_gear_side = Region("Reservoir Gear Side", world.player, world.multiworld)
    reservoir_fountain_side = Region(RESERVOIR_FOUNTAIN_SIDE, world.player, world.multiworld)
    reservoir_bottom = Region(RESERVOIR_BOTTOM, world.player, world.multiworld)
    rotating_gear = Region(ROTATING_GEAR, world.player, world.multiworld)
    safehouse = Region(SAFEHOUSE, world.player, world.multiworld)
    torch_chamber = Region(TORCH_CHAMBER, world.player, world.multiworld)
    the_underpass = Region(THE_UNDERPASS, world.player, world.multiworld)
    aries_court = Region(ARIES_COURT, world.player, world.multiworld)
    the_well = Region(THE_WELL, world.player, world.multiworld)
    campsite = Region(CAMPSITE, world.player, world.multiworld)
    grounds = Region("Grounds", world.player, world.multiworld)
    private_drive = Region("Private Drive", world.player, world.multiworld)
    apple_orchard = Region(APPLE_ORCHARD, world.player, world.multiworld)
    gemstone_cavern = Region(GEMSTONE_CAVERN, world.player, world.multiworld)
    sealed_entrance = Region(SEALED_ENTRANCE, world.player, world.multiworld)
    blakbridge_grotto = Region(BLACKBRIDGE_GROTTO, world.player, world.multiworld)
    orindian_ruins = Region(ORINDIAN_RUINS, world.player, world.multiworld)
    tunnel_area_entrance = Region(TUNNEL_AREA_ENTRANCE, world.player, world.multiworld)
    west_path = Region(WEST_PATH, world.player, world.multiworld)
    outer_room = Region(OUTER_ROOM, world.player, world.multiworld)
    foundation_elevator = Region(FOUNDATION_ELEVATOR, world.player, world.multiworld)
    tunnel_area_post_crates = Region(TUNNEL_AREA_PAST_CRATES, world.player, world.multiworld)
    tunnel_area_post_normal_locked_door = Region("Tunnel Area Past Normal Locked Door", world.player, world.multiworld)
    tunnel_area_post_basement_key_door = Region(TUNNEL_AREA_PAST_BASEMENT_KEY_DOOR, world.player, world.multiworld)
    tunnel_area_post_security_door = Region("Tunnel Area Past Security Door", world.player, world.multiworld)
    tunnel_area_post_weak_wall = Region("Tunnel Area Past Weak Wall", world.player, world.multiworld)
    tunnel_area_post_red_door = Region("Tunnel Area Past Red Door", world.player, world.multiworld)
    tunnel_area_post_candle_door = Region("Tunnel Area Past Candle Door", world.player, world.multiworld)
    tunnel_area_post_sealed_door = Region(TUNNEL_AREA_PAST_SEALED_DOOR, world.player, world.multiworld)
    tunnel_area_post_blue_door = Region("Tunnel Area Past Blue Door", world.player, world.multiworld)
    atelier = Region("The Atelier", world.player, world.multiworld)

    regions = [
        abandoned_mine,
        excavation_tunnel,
        basement,
        catacombs,
        inner_sanctum,
        the_precipice,
        reservoir_gear_side,
        reservoir_fountain_side,
        reservoir_bottom,
        rotating_gear,
        safehouse,
        torch_chamber,
        the_underpass,
        aries_court,
        the_well,
        campsite,
        grounds,
        private_drive,
        apple_orchard,
        gemstone_cavern,
        sealed_entrance,
        blakbridge_grotto,
        orindian_ruins,
        tunnel_area_entrance,
        west_path,
        outer_room,
        foundation_elevator,
        tunnel_area_post_crates,
        tunnel_area_post_normal_locked_door,
    ]

    if (utils.is_sanctums_shuffled(world)):
        regions.extend([
            orinda_aries_sanctum,
            fenn_aries_sanctum,
            arch_aries_sanctum,
            eraja_sanctum,
            corarica_sanctum,
            mora_jai_sanctum,
            verra_sanctum,
            nuance_sanctum,
        ])
    else:
        regions.extend(sanctums)
        
    if world.options.goal_type.value > 0:
        regions.extend([
            tunnel_area_post_basement_key_door,
            tunnel_area_post_security_door,
            tunnel_area_post_weak_wall,
            tunnel_area_post_red_door,
            tunnel_area_post_candle_door,
            tunnel_area_post_sealed_door,
            tunnel_area_post_blue_door,
            atelier,
        ])

    for k, v in rooms.items():
        # if world.options.goal_type.value <= 1:
        #     if k in [TREASURE_TROVE, GIFT_SHOP] \
        #         or (world.options.trophy_sanity == False and k == TROPHY_ROOM):

        #         continue
        
        regions.append(Region(k, world.player, world.multiworld))

    world.multiworld.regions += regions

    ###################
    # CONNECT REGIONS #
    ###################

    # Get regions I am going to need later.
    tomb = world.get_region(TOMB)
    garage = world.get_region(GARAGE)
    library = world.get_region(LIBRARY)
    foundation = world.get_region(THE_FOUNDATION)
    entrance_hall = world.get_region(ENTRANCE_HALL)
    antechamber = world.get_region(ANTECHAMBER)
    pool = world.get_region(THE_POOL)

    # Go through the rooms and connect them to the outer room/campsite (starting area)
    for k, v in rooms.items():
        if world.options.goal_type.value <= 1:
            if k in [TREASURE_TROVE, GIFT_SHOP] \
                or (world.options.trophy_sanity == False and k == TROPHY_ROOM):
                room = world.get_region(k)
                entrance_hall.connect(
                                    room,
                                    f"Entrance Hall {k}",
                                    CanReachPickPosition(k) & Has("Does it never end?"),
                                )
                continue
        
        room = world.get_region(k)

        if v[OUTER_ROOM_KEY]:

            # Connect outer room only rooms to outer room.
            outer_room.connect(
                room,
                f"Outer Room To {k}",
                Has(k),
            )
        else:

            # Connecting rooms to shrine'ed outer room is unnecessary
            # because the rooms will already be considered to have access via shrines very requirement.

            # Connect all other rooms to campsite (entrance hall?) if you have that room unlocked

            if k == ANTECHAMBER:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Antechamber",
                    (CanReachPickPosition(ANTECHAMBER) &
                    (
                        CanReachRegion(GREAT_HALL) |
                        (CanReachRegion(GREENHOUSE) & CanReachItemLocation(BROKEN_LEVER, parent_region_name=ENTRANCE_HALL)) |
                        MechanariumDoorRule(1) |
                        (CanReachRegion(WEIGHT_ROOM) & CanReachItemLocation(POWER_HAMMER, parent_region_name=ENTRANCE_HALL)) |
                        CanReachRegion(SECRET_GARDEN)
                        # This check is redundant
                        # (CanReachRegion(SECRET_GARDEN) & CanReachItemLocation(POWER_HAMMER))
                    )),
                )

            elif k == ROOM_46:
                antechamber.connect(
                    room,
                    "Antechamber To Room 46",
                    Has("North Lever Access"),
                )
            elif k == BOOKSHOP:
                library.connect(
                    room,
                    "Library To Bookshop",
                    # Has("Bookshop"), # Item disabled atm bc the mod can't control the drafting logic for it.
                ) # Can only be drafted from the library, so only requires having the bookshop as an item.
            elif k == THE_ARMORY:
                entrance_hall.connect(
                    room,
                    "Entrance Hall The Armory",
                    (CanReachRegion(ARIES_COURT) & CanReachPickPosition(THE_ARMORY)),
                )
            #
            # This is only necessary if we track the day count
            #
            # elif k == "Gallery":
            #     entrance_hall.connect(
            #         room,
            #         f"Entrance Hall {k}",
            #         lambda state: state.has(k, world.player) and state.can_reach_region(ROOM_46, world.player),
            #     ) # Has reached Room 46 or Day Count is >= 46, but < 363; Very rarily possible without either with a Silver Key, but that seems to be a bug
            elif k == TROPHY_ROOM:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Trophy Room",
                    ((CanReachRegion(ROOM_46) | Or(
                                CanReachLocation("Full House Trophy", parent_region_name=ENTRANCE_HALL),
                                CanReachLocation("Trophy of Invention", parent_region_name=WORKSHOP),
                                CanReachLocation("Trophy of Drafting", parent_region_name=MAIL_ROOM),
                                CanReachLocation("Trophy of Wealth", parent_region_name=SHOWROOM),
                                options=[OptionFilter(TrophySanity, True)]
                            )
                        ) & CanReachPickPosition(TROPHY_ROOM)),
                ) # Has reached Room 46 or has one of the 4 listed Trophies
            elif k == GIFT_SHOP:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Gift Shop",
                    (CanReachRegion(ROOM_46) & CanReachPickPosition(GIFT_SHOP)),
                ) # Has reached Room 46
            elif k == ROOM_8:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Room 8",
                    (CanReachItemLocation(KEY_8, parent_region_name=ENTRANCE_HALL) & CanReachPickPosition(ROOM_8, always_have=True)),
                ) # Has Key 8
            elif k == SECRET_GARDEN:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Secret Garden",
                    (CanReachItemLocation(SECRET_GARDEN_KEY, parent_region_name=ENTRANCE_HALL) & CanReachPickPosition(SECRET_GARDEN, always_have=True)),
                )
            elif k in classrooms and k != CLASSROOM_1:
                if k == CLASSROOM_EXAM:
                    prev = CLASSROOM_8
                    cnum = 9
                else:
                    cnum = int(k[-1])
                    prev = f"{CLASSROOM} {cnum - 1}"
                world.get_region(prev).connect(
                    room,
                    f"{prev} {k}",
                    Has("Progressive Classroom", count=cnum) & CanReachRegion(SCHOOLHOUSE),
                )
            elif k == CLASSROOM_1:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Classroom 1",
                    Has("Progressive Classroom"),
                )

            elif k in [BOILER_ROOM, PUMP_ROOM, SAUNA, LOCKER_ROOM]:
                pool.connect(
                    room,
                    f"The Pool To {k}",
                    Has(k)
                )
            
            elif k == MORNING_ROOM:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Morning Room",
                    CanReachPickPosition(MORNING_ROOM) & CanReachRegion(KITCHEN), # Requires Kitchen or Breakfast Nook, but we don't handle room upgrades yet.
                )

            elif k == THRONE_ROOM:
                entrance_hall.connect(
                    room,
                    "Entrance Hall Throne Room",
                    And(
                        CanReachPickPosition(THRONE_ROOM), 
                        Or(
                            can_see_for_ut,
                            CanReachLocation("Floorplan - Throne Room", parent_region_name=ORINDIAN_RUINS), # This is a lie to prevent the Throne Room from being placed early in logic, which was forcing the other routes much later in logic.
                            options=[OptionFilter(ThroneRoomProminence, ThroneRoomProminence.option_controlled)],
                            filtered_resolution = True
                        )
                    ), 
                )
            elif k == ENTRANCE_HALL:
                continue
            else:

                entrance_hall.connect(
                    room,
                    f"Entrance Hall {k}",
                    CanReachPickPosition(k),
                )
    
    foundation.connect(
        foundation_elevator,
        "Foundation To Foundation Elevator",
        # TODO: Require guaranteed back controls access (be able to get to the top left/top right corner (the foundation can contextually be used) and have a J for the corner and have an additional J or T for next to the corner)
    )

    campsite.connect(
        private_drive,
        "Campsite To Private Drive",
    )
    campsite.connect(
        apple_orchard,
        "Campsite To Apple Orchard",
        Has(APPLE_ORCHARD),
    )
    campsite.connect(
        gemstone_cavern,
        "Campsite To Gemstone Cavern",
        Has(GEMSTONE_CAVERNS) & CanReachLocation("VAC Controls", parent_region_name=UTILITY_CLOSET),
    )  # Rules of are found in office emails. Solution is in office emails. May be able to adjust pattern?
    private_drive.connect(
        blakbridge_grotto,
        "Private Drive To Blackbridge Grotto",
        Has(BLACKBRIDGE_GROTTO) & CanReachLocation("Laboratory Puzzle", parent_region_name=LABORATORY),
    )
    private_drive.connect(grounds, "Private Drive To Grounds")
    blakbridge_grotto.connect(
        orindian_ruins,
        "Blackbridge Grotto To Orindian Ruins",
        (CanReachItemLocation(MICROCHIP_1, parent_region_name=WEST_PATH) & CanReachItemLocation(MICROCHIP_2, parent_region_name=ENTRANCE_HALL) & CanReachItemLocation(MICROCHIP_3, parent_region_name=BLACKBRIDGE_GROTTO)),
    )
    grounds.connect(
        the_precipice,
        "Grounds To Precipice",
        (CanReachRegion(APPLE_ORCHARD) & CanReachRegion(SCHOOLHOUSE) & CanReachRegion(HOVEL) & CanReachRegion(GEMSTONE_CAVERN)),
    )
    grounds.connect(
        sealed_entrance,
        "Grounds To Sealed Entrance",
        (CanReachItemLocation(POWER_HAMMER, parent_region_name=WORKSHOP)),
    )
    grounds.connect(entrance_hall, "Grounds To Entrance Hall")

    sealed_entrance.connect(
        grounds,
        "Sealed Entrance To Grounds",
        (CanReachItemLocation(POWER_HAMMER, parent_region_name=WORKSHOP)),
    )
    the_precipice.connect(
        aries_court,
        "Precipice to Aries Court",
        And(
            *[Has(piece) for piece in [
                "Chess Piece King",
                "Chess Piece Queen",
                "Chess Piece Rook",
                "Chess Piece Knight",
                "Chess Piece Bishop",
                "Chess Piece Pawn",
            ]]
        ),
    )
    sealed_entrance.connect(
        basement,
        "Sealed Entrance To Basement",
        CanReachItemLocation(POWER_HAMMER, parent_region_name=WORKSHOP),
    )
    basement.connect(
        sealed_entrance,
        "Basement To Sealed Entrance",
        CanReachItemLocation(POWER_HAMMER, parent_region_name=WORKSHOP),
    )
    basement.connect(
        reservoir_gear_side,
        "Basement To Reservoir Gear Side",
    )
    reservoir_gear_side.connect(
        rotating_gear,
        "Reservoir Gear Side To Rotating Gear",
    )
    rotating_gear.connect(
        reservoir_gear_side,
        "Rotating Gear To Reservoir Gear Side",
    )
    the_underpass.connect(
        inner_sanctum,
        "The Underpass To Inner Sanctum",
    )

    if (utils.is_sanctums_progressive(world)):
        for i in range(len(sanctums)):
            inner_sanctum.connect(
                sanctums[i],
                f"Inner Sanctum To Sanctum {i + 1}",
                CanReachItemLocationsFromList(*sanctum_keys, count=i+1),
            )
    else:
        inner_sanctum.connect(
            orinda_aries_sanctum,
            "Inner Sanctum To Orinda Aries Sanctum",
            Has(f"Sanctum Unlock - {ORINDA_ARIES_SANCTUM}"),
        )
        inner_sanctum.connect(
            fenn_aries_sanctum,
            "Inner Sanctum To Fenn Aries Sanctum",
            Has(f"Sanctum Unlock - {FENN_ARIES_SANCTUM}"),
        )
        inner_sanctum.connect(
            arch_aries_sanctum,
            "Inner Sanctum To Arch Aries Sanctum",
            Has(f"Sanctum Unlock - {ARCH_ARIES_SANCTUM}"),
        )
        inner_sanctum.connect(
            eraja_sanctum,
            "Inner Sanctum To Eraja Sanctum",
            Has(f"Sanctum Unlock - {ERAJA_SANCTUM}"),
        )
        inner_sanctum.connect(
            corarica_sanctum,
            "Inner Sanctum To Corarica Sanctum",
            Has(f"Sanctum Unlock - {CORARICA_SANCTUM}"),
        )
        inner_sanctum.connect(
            mora_jai_sanctum,
            "Inner Sanctum To Mora Jai Sanctum",
            Has(f"Sanctum Unlock - {MORA_JAI_SANCTUM}"),
        )
        inner_sanctum.connect(
            verra_sanctum,
            "Inner Sanctum To Verra Sanctum",
            Has(f"Sanctum Unlock - {VERRA_SANCTUM}"),
        )
        inner_sanctum.connect(
            nuance_sanctum,
            "Inner Sanctum To Nuance Sanctum",
            Has(f"Sanctum Unlock - {NUANCE_SANCTUM}"),
        )


    abandoned_mine.connect(
        excavation_tunnel,
        "Abandoned Mine To Excavation Tunnel",
        CanReachRegion(RESERVOIR_FOUNTAIN_SIDE),
    )
    excavation_tunnel.connect(
        abandoned_mine,
        "Excavation Tunnel To Abandoned Mine",
        CanReachRegion(RESERVOIR_FOUNTAIN_SIDE),
    )
    excavation_tunnel.connect(
        torch_chamber,
        "Excavation Tunnel To Torch Chamber",
    )
    excavation_tunnel.connect(
        reservoir_fountain_side,
        "Excavation Tunnel To Reservoir Fountain Side",
    )
    reservoir_fountain_side.connect(
        excavation_tunnel,
        "Reservoir Fountain Side To Excavation Tunnel",
    )

    if world.options.goal_type.value > 0:
        the_well.connect(
            reservoir_fountain_side,
            "Well To Reservoir Fountain Side",
            CanReachItemLocation(BASEMENT_KEY, parent_region_name=ANTECHAMBER),
        )

    west_path.connect(
        grounds,
        "West Path To Grounds",
    )
    # grounds.connect(
    #     west_path,
    #     "Grounds To West Path",
    #     Has("West Gate Path"),
    # )
    tomb.connect(
        catacombs,
        "Tomb to Catacombs",
    )
    catacombs.connect(
        excavation_tunnel,
        "Catacombs to Excavation Tunnel",
    )
    west_path.connect(
        outer_room,
        "West Path To Outer Room",
    )
    garage.connect(
        west_path,
        "Garage To West Path",
        Or(CanReachRegion(UTILITY_CLOSET), CanReachRegion(BOILER_ROOM)),
    )
    if world.options.goal_type.value > 0:
        foundation_elevator.connect(
            basement,
            "Foundation Elevator To Basement",
            CanReachItemLocation(BASEMENT_KEY, parent_region_name=ANTECHAMBER),
        )
    if world.options.goal_type.value > 0:
        basement.connect(
            foundation_elevator,
            "Basement to Foundation Elevator", # Foundation Basement more precisely
            CanReachItemLocation(BASEMENT_KEY, parent_region_name=ANTECHAMBER),
        )
    torch_chamber.connect(
        the_precipice,
        "Torch Chamber To Precipice",
        Or(
            CanReachItemLocation(BURNING_GLASS, parent_region_name=WORKSHOP),
            CanReachItemLocation(TORCH, parent_region_name=THE_ARMORY),
        ),
    )

    grounds.connect(
        tunnel_area_entrance,
        "Grounds To Tunnel Area Entrance",
    )
    tunnel_area_entrance.connect(
        tunnel_area_post_crates,
        "Tunnel Area Entrance To Tunnel Area Post Crates",
        And(
            AdvancedExperimentRule(force=True),
            Or(
                CanReachItemLocation(BURNING_GLASS, parent_region_name=WORKSHOP),
                CanReachItemLocation(TORCH, parent_region_name=THE_ARMORY),
            ),
        ),        
    )
    tunnel_area_post_crates.connect(
        tunnel_area_post_normal_locked_door,
        "Tunnel Area Post Crates to Tunnel Area Post Normal Locked Door",
    )
    if world.options.goal_type.value > 0:
        tunnel_area_post_normal_locked_door.connect(
            tunnel_area_post_basement_key_door,
            "Tunnel Area Post Normal Locked Door to Tunnel Area Post Basement Key",
            CanReachItemLocation(BASEMENT_KEY, parent_region_name=ANTECHAMBER),
        )
        tunnel_area_post_basement_key_door.connect(
            tunnel_area_post_security_door,
            "Tunnel Area Post Basement Key to Tunnel Area Post Security Door",
            CanReachItemLocation(KEYCARD, parent_region_name=ENTRANCE_HALL),
        )
        tunnel_area_post_security_door.connect(
            tunnel_area_post_weak_wall,
            "Tunnel Area Post Security Door to Tunnel Area Post Weak Wall",
            CanReachItemLocation(POWER_HAMMER, parent_region_name=WORKSHOP),
        )
        tunnel_area_post_weak_wall.connect(
            tunnel_area_post_red_door,
            "Tunnel Area Post Weak Wall to Tunnel Area Post Red Door",
            CanReachRegion(BOILER_ROOM),
        )
        tunnel_area_post_red_door.connect(
            tunnel_area_post_candle_door,
            "Tunnel Area Post Red Door to Tunnel Area Post Candle Door",
        )
        tunnel_area_post_candle_door.connect(
            tunnel_area_post_sealed_door,
            "Tunnel Area Post Candle Door to Tunnel Area Post Sealed Door",
            And(
                CanReachItemLocation(MICROCHIP_1, parent_region_name=WEST_PATH),
                CanReachItemLocation(MICROCHIP_2, parent_region_name=ENTRANCE_HALL),
                CanReachItemLocation(MICROCHIP_3, parent_region_name=BLACKBRIDGE_GROTTO),
            ),
        )
        tunnel_area_post_sealed_door.connect(
            tunnel_area_post_blue_door,
            "Tunnel Area Post Sealed Door to Tunnel Area Post Blue Door",
            Has("Blue Door Access"),
            # No item called blue door access RN.
        )

    ###################################
    # COMPLEX REGION CONNECTION LOGIC #
    ###################################
    reservoir_gear_side.connect(
        safehouse,
        "Reservoir Gear Side To Safehouse",
        And(
            CanReachRegion(PUMP_ROOM),
            CanReachRegion(RESERVOIR_FOUNTAIN_SIDE),
            CanReachRegion(BASEMENT),
        ),
    )  # Pump Room & Fountain Side Access. (take fountain side to gear side, lower again, and make it back down on gear side.)
    reservoir_gear_side.connect(
        reservoir_bottom,
        "Reservoir Gear Side To Reservoir Bottom",
        And(
            CanReachRegion(PUMP_ROOM),
            CanReachRegion(RESERVOIR_FOUNTAIN_SIDE),
            CanReachRegion(BASEMENT),
        ),
    )  # Pump Room and boiler room (both this and safehouse require ability to get to gear side NOT through well side.)
    rotating_gear.connect(
        the_underpass,
        "Rotating Gear To Underpass",
        And(
            CanReachRegion(RESERVOIR_FOUNTAIN_SIDE),
            CanReachRegion("Reservoir Gear Side"),
        ),
    )  # Require Dual side access
    # rotating_gear.connect(
    #     abandoned_mine,
    #     "Rotating Gear To Abandoned Mine",
    # )
    reservoir_fountain_side.connect(
        reservoir_gear_side,
        "Reservoir Fountain Side To Reservoir Gear Side",
        And(
            CanReachRegion(PUMP_ROOM),
            Or(
                CanReachRegion(TOMB),
                CanReachRegion(BOILER_ROOM)
                # TODO: Through Precipice
            )
        ),
    )  # Pump Room

    if world.options.goal_type.value > 0:
        outer_room.connect(
            atelier,
            "Outer Room To Atelier",
            And(
                CanReachRegion(SECRET_PASSAGE),
                CanReachRegion(SHRINE),
                CanReachItemLocation(WATERING_CAN, parent_region_name=ENTRANCE_HALL),
                # TODO: and Coat Check/Moon Pendant and any Green Room and Trading Post and Burning Glass/Torch and Throne of the Blue Prince/(Room 8 Key and Vault)
            ),
        )

    grounds.connect(
        the_well,
        "Grounds To The Well",
        CanReachRegion(PUMP_ROOM),
    )