from BaseClasses import CollectionState, Location
from ..options import GoalType
from ..test import BluePrinceTestBase
from ..data_rooms import rooms, core_rooms
from ..constants import *

class TestRegionAccess(BluePrinceTestBase):
    options = {
        "room_draft_sanity": True,
        "standard_item_sanity": True,
        "workshop_sanity": True,
        "upgrade_disk_sanity": True,
        "key_sanity": True,
        "special_shop_sanity": True,
        "goal_type": GoalType.option_blueprints,
        "dev_testing": True,
    }

    def test_starting_from_campsite(self) -> None:
        self.assertTrue(self.can_reach_region(CAMPSITE))
        self.assertTrue(self.can_reach_region(ENTRANCE_HALL))
        self.assertTrue(self.can_reach_region("Grounds"))
        self.assertTrue(self.can_reach_region("Private Drive"))
        self.assertTrue(self.can_reach_region(TUNNEL_AREA_ENTRANCE))
    
    def test_build_path_to_garage(self) -> None:
        if not self.multiworld.state.has(GARAGE, self.player):
            self.assertFalse(self.can_reach_region(GARAGE), "Garage should not be reachable without having the Garage as an item")
            self.collect_by_name(GARAGE)
        if not self.can_reach_region(GARAGE):
            self.collect_by_name([HALLWAY, SPARE_ROOM, PASSAGEWAY])
            self.collect_by_name(OFFICE)
        self.assertTrue(self.can_reach_region(GARAGE), "Garage should be reachable after collecting at least 1 I piece and at least 1 J piece as items")

    def test_outer_room_requires_garage_utility_closet(self) -> None:
        self.collect_all_but([GARAGE, UTILITY_CLOSET, BOILER_ROOM, WEST_GATE_PATH])
        self.assertFalse(self.can_reach_region(OUTER_ROOM), "Outer Room should not be reachable without having the Utility Closet as an item")
        self.collect_by_name(UTILITY_CLOSET)
        self.assertFalse(self.can_reach_region(OUTER_ROOM), "Outer Room should not be reachable without having the Garage as an item")
        self.collect_by_name(GARAGE)
        self.assertTrue(self.can_reach_region(OUTER_ROOM), "Outer Room should be reachable after collecting the Garage as an item")

    def test_outer_room_requires_garage_boiler_room(self) -> None:
        self.remove(self.multiworld.get_items())
        self.collect_all_but([GARAGE, THE_POOL, BOILER_ROOM, UTILITY_CLOSET, WEST_GATE_PATH])
        if not self.multiworld.state.has(GARAGE, self.player):
            self.assertFalse(self.can_reach_region(OUTER_ROOM), "Outer Room should not be reachable without having the Garage as an item")
            self.collect_by_name(GARAGE)
        if not self.multiworld.state.has(THE_POOL, self.player):
            self.assertFalse(self.can_reach_region(OUTER_ROOM), "Outer Room should not be reachable without having The Pool as an item")
            self.collect_by_name(THE_POOL)
        if not self.multiworld.state.has(BOILER_ROOM, self.player):
            self.assertFalse(self.can_reach_region(OUTER_ROOM), "Outer Room should not be reachable without having the Boiler Room as an item")
            self.collect_by_name(BOILER_ROOM)
        self.assertTrue(self.can_reach_region(OUTER_ROOM), "Outer Room should be reachable after collecting the Garage as an item")

    def test_outer_rooms_require_room_item(self) -> None:
        self.collect_by_name([HALLWAY, SPARE_ROOM, PASSAGEWAY])
        self.collect_by_name(OFFICE)
        self.assertFalse(self.can_reach_region(OUTER_ROOM), "Outer Room should not be reachable without having the Garage as an item")
        self.collect_by_name(GARAGE)
        self.collect_by_name(UTILITY_CLOSET)
        self.assertTrue(self.can_reach_region(OUTER_ROOM), "Outer Room should be reachable after collecting the Garage as an item")

        for room,v in rooms.items():
            if not v[OUTER_ROOM_KEY]:
                continue

            self.assertFalse(self.can_reach_region(room), f"{room} should not be reachable without having the room as an item")
            self.collect_by_name(room)
            self.assertTrue(self.can_reach_region(room), f"{room} should be reachable after collecting the room as an item")
    
    def test_gemstone_cavern_requires_gemstone_caverns(self) -> None:
        self.collect_all_but([GEMSTONE_CAVERNS, UTILITY_CLOSET])
        self.assertFalse(self.can_reach_region(GEMSTONE_CAVERN), "Gemstone Caverns should not be reachable without having the Gemstone Caverns as an item")
        self.collect_by_name(GEMSTONE_CAVERNS)
        if not self.multiworld.state.has(UTILITY_CLOSET, self.player):
            self.assertFalse(self.can_reach_region(GEMSTONE_CAVERN), "Gemstone Caverns should not be reachable without having the Utility Closet as an item")
        self.collect_by_name(UTILITY_CLOSET)
        self.assertTrue(self.can_reach_region(GEMSTONE_CAVERN), "Gemstone Caverns should be reachable after collecting the Gemstone Caverns as an item")

    def test_blackbridge_grotto_requires_blackbridge_grotto_item(self) -> None:
        self.collect_all_but([BLACKBRIDGE_GROTTO, LABORATORY, BOILER_ROOM, THE_POOL])
        self.assertFalse(self.can_reach_region(BLACKBRIDGE_GROTTO), "Blackbridge Grotto should not be reachable without having the Blackbridge Grotto as an item")
        self.collect_by_name([BLACKBRIDGE_GROTTO, LABORATORY, BOILER_ROOM, THE_POOL])
        self.assertTrue(self.can_reach_region(BLACKBRIDGE_GROTTO), "Blackbridge Grotto should be reachable after collecting the Blackbridge Grotto as an item")

    def test_the_precipice_requires_gas_valves(self) -> None:
        self.assertFalse(self.can_reach_region(THE_PRECIPICE), "The Precipice should not be reachable without having all Gas Valves")
        self.collect_by_name(APPLE_ORCHARD)
        self.assertFalse(self.can_reach_region(THE_PRECIPICE), "The Precipice should not be reachable without having all Gas Valves")
        self.collect_by_name([GEMSTONE_CAVERNS, UTILITY_CLOSET])
        self.assertFalse(self.can_reach_region(THE_PRECIPICE), "The Precipice should not be reachable without having all Gas Valves")
        self.collect_by_name([GARAGE, HALLWAY, WEST_WING_HALL, PANTRY, BEDROOM])
        self.collect_by_name(SCHOOLHOUSE)
        self.assertFalse(self.can_reach_region(THE_PRECIPICE), "The Precipice should not be reachable without having all Gas Valves")
        self.collect_by_name(HOVEL)
        self.debug_print_regions_items_locations(True)
        self.assertTrue(self.can_reach_region(THE_PRECIPICE), "The Precipice should be reachable after having all Gas Valves")
    
    def test_orindian_ruins_requires_microchips(self) -> None:
        self.collect_by_name([HALLWAY, UTILITY_CLOSET, GARAGE, SHOVEL, SLEDGE_HAMMER, ATTIC, BLACKBRIDGE_GROTTO, LABORATORY, BOILER_ROOM, THE_POOL])
        self.assertFalse(self.can_reach_region(ORINDIAN_RUINS), "Orindian Ruins should not be reachable without having all Microchips")
        self.collect_by_name(MICROCHIP_1)
        self.assertFalse(self.can_reach_region(ORINDIAN_RUINS), "Orindian Ruins should not be reachable without having all Microchips")
        self.collect_by_name(MICROCHIP_2)
        self.assertFalse(self.can_reach_region(ORINDIAN_RUINS), "Orindian Ruins should not be reachable without having all Microchips")
        self.collect_by_name(MICROCHIP_3)
        self.assertTrue(self.can_reach_region(ORINDIAN_RUINS), "Orindian Ruins should be reachable after having all Microchips")
    
    def test_sealed_entrance_requires_power_hammer(self) -> None:
        self.collect_by_name([WORKSHOP, COURTYARD, STOREROOM, SLEDGE_HAMMER, BATTERY_PACK, BROKEN_LEVER])
        self.assertFalse(self.can_reach_region(SEALED_ENTRANCE), "Sealed Entrance should not be reachable without having the Power Hammer")
        self.collect_by_name(POWER_HAMMER)
        self.assertTrue(self.can_reach_region(SEALED_ENTRANCE), "Sealed Entrance should be reachable after having the Power Hammer")

    def test_the_underpass_requires_reservoir_both_sides(self) -> None:
        self.assertFalse(self.can_reach_region(THE_UNDERPASS), "The Underpass should not be reachable without having the Reservoir on both sides")
        self.collect_by_name([POWER_HAMMER, BASEMENT_KEY, HALLWAY, SPARE_ROOM, WORKSHOP, ATTIC, COURTYARD, GREENHOUSE, SLEDGE_HAMMER, BROKEN_LEVER, BATTERY_PACK, VERANDA, THE_POOL, OBSERVATORY, CORRIDOR, MUSIC_ROOM, SECRET_GARDEN_KEY, SHOWROOM, WEST_WING_HALL, EAST_WING_HALL, KEY_8, BALLROOM, GREAT_HALL])
        self.assertFalse(self.can_reach_region(THE_UNDERPASS), "The Underpass should not be reachable without having the Reservoir on both sides")
        self.collect_by_name(PUMP_ROOM)
        self.assertTrue(self.can_reach_region("Reservoir Gear Side"), "Reservoir Gear side should be reachable with Basement access")
        self.assertTrue(self.can_reach_region("Reservoir Fountain Side"), "Reservoir Fountain side should be reachable with Well access and Basement Key")
        self.assertTrue(self.can_reach_region(THE_UNDERPASS), "The Underpass should be reachable after having the Reservoir on both sides")
    
    def test_aries_court_requires_chess_pieces(self) -> None:
        self.collect_by_name([APPLE_ORCHARD, GEMSTONE_CAVERNS, SCHOOLHOUSE, HOVEL, UTILITY_CLOSET, GARAGE, LABORATORY, BOILER_ROOM, THE_POOL])
        # Precipice

        if not self.multiworld.state.has("Chess Piece King", self.player):
            self.assertFalse(self.can_reach_region(ARIES_COURT), "Aries Court should not be reachable without having all Chess Pieces")
            self.collect_by_name(OFFICE)
            self.assertTrue(self.can_reach_region(OFFICE), f"Should be able to reach the Office")
            self.assertTrue(self.multiworld.state.has("Chess Piece King", self.player), "Should have the Chess Piece King in inventory after collecting the Office")
        if not self.multiworld.state.has("Chess Piece Queen", self.player):
            self.assertFalse(self.can_reach_region(ARIES_COURT), "Aries Court should not be reachable without having all Chess Pieces")
            self.collect_by_name(STUDY)
            self.assertTrue(self.multiworld.state.has("Chess Piece Queen", self.player), "Should have the Chess Piece Queen in inventory after collecting the Study")
        if not self.multiworld.state.has("Chess Piece Rook", self.player):
            self.assertFalse(self.can_reach_region(ARIES_COURT), "Aries Court should not be reachable without having all Chess Pieces")
            self.collect_by_name(NOOK)
            self.assertTrue(self.multiworld.state.has("Chess Piece Rook", self.player), "Should have the Chess Piece Rook in inventory after collecting the Nook")
        if not self.multiworld.state.has("Chess Piece Knight", self.player):
            self.assertFalse(self.can_reach_region(ARIES_COURT), "Aries Court should not be reachable without having all Chess Pieces")
            self.collect_by_name(SECURITY)
            self.assertTrue(self.multiworld.state.has("Chess Piece Knight", self.player), "Should have the Chess Piece Knight in inventory after collecting the Security")
        if not self.multiworld.state.has("Chess Piece Bishop", self.player):
            self.assertFalse(self.can_reach_region(ARIES_COURT), "Aries Court should not be reachable without having all Chess Pieces")
            self.collect_by_name(CHAPEL)
            self.assertTrue(self.multiworld.state.has("Chess Piece Bishop", self.player), "Should have the Chess Piece Bishop in inventory after collecting the Chapel")
        if not self.multiworld.state.has("Chess Piece Pawn", self.player):
            self.assertFalse(self.can_reach_region(ARIES_COURT), "Aries Court should not be reachable without having all Chess Pieces")
            self.collect_by_name(DEN)
            self.assertTrue(self.multiworld.state.has("Chess Piece Pawn", self.player), "Should have the Chess Piece Pawn in inventory after collecting the Den")
            
        self.assertTrue(self.can_reach_region(ARIES_COURT), "Aries Court should be reachable after having all Chess Pieces")
    
    def test_basement_requires_the_foundation_and_basement_key(self) -> None:
        self.collect_by_name([HALLWAY, TUNNEL, GREAT_HALL, COURTYARD, FOYER, SPARE_ROOM, WORKSHOP])
        self.assertFalse(self.can_reach_region(BASEMENT), "Basement should not be reachable without having the Foundation")
        self.collect_by_name(THE_FOUNDATION)
        self.assertFalse(self.can_reach_region(BASEMENT), "Basement should not be reachable without having the Basement Key")
        self.collect_by_name(BASEMENT_KEY)
        self.assertTrue(self.can_reach_region(BASEMENT), "Basement should be reachable after having the Foundation and Basement Key")
    
    def test_room_8_requires_key_8(self) -> None:
        self.collect_all_but([KEY_8])
        self.assertFalse(self.can_reach_region(ROOM_8), "Room 8 should not be reachable without having Key 8")
        self.collect_by_name(KEY_8)
        self.assertTrue(self.can_reach_region(ROOM_8), "Room 8 should be reachable after having Key 8")

    def test_can_reach_showroom_items(self):
        self.collect_by_name([SHOWROOM, VAULT])
        self.assertTrue(self.can_reach_region(SHOWROOM), "Showroom should be reachable after having the Showroom item")
        self.assertTrue(self.can_reach_location("First Pickup - CHRONOGRAPH"), "CHRONOGRAPH First Pickup should be reachable after having the Showroom item")

    def test_edge_case_regions_reachable(self) -> None:
        self.collect_all_but([])
        self.can_reach_region(TUNNEL_AREA_PAST_BASEMENT_KEY_DOOR)
        self.can_reach_region('Tunnel Area Past Blue Door') # shortcut testing all regions in Tunnel Area by just testing the end and the first one that was causing issues
        self.can_reach_region(TROPHY_ROOM)
        self.can_reach_region(GIFT_SHOP)
        self.can_reach_region(TREASURE_TROVE)