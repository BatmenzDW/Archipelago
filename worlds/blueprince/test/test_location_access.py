from BaseClasses import CollectionState, Location
from ..rules import CanReachItemLocation
from ..options import GoalType
from ..test import BluePrinceTestBase
from ..data_rooms import rooms, core_rooms
from ..constants import *
from ..locations import LOCATION_NAME_TO_ID
from ..items import ITEM_NAME_TO_ID

class TestLocationAccess(BluePrinceTestBase):
    options = {
        "room_draft_sanity": True,
        "goal_type": GoalType.option_room46,
        "dev_testing": True,
    }

    def test_all_location_ids_unique(self):
        mem = dict()
        for name, id in LOCATION_NAME_TO_ID.items():
            if id in mem:
                self.fail(f"Duplicate location ID {id} for {name} and {mem[id]}")
            mem[id] = name

    def test_can_reach_tunnel_after_crates(self):
        self.collect_all_but([LABORATORY, MICROCHIP_1, MICROCHIP_2, MICROCHIP_3, BURNING_GLASS, TORCH, SATELLITE_DISH])
        self.assertFalse(self.can_reach_region(TUNNEL_AREA_PAST_CRATES), "Tunnel Area Past Crates should not be reachable without having crate experiment")
        self.collect_by_name([LABORATORY, MICROCHIP_1, MICROCHIP_2, MICROCHIP_3, TORCH, SATELLITE_DISH])
        self.assertTrue(self.can_reach_region(TUNNEL_AREA_PAST_CRATES), "Tunnel Area Past Crates should be reachable after having crate experiment")

    def test_can_reach_compass(self):
        self.collect_by_name([CLOSET, COMPASS])
        self.debug_print_regions_items_locations(True)
        self.assertTrue(self.can_reach_location("First Pickup - COMPASS"), "COMPASS First Pickup should be reachable after having ")
        self.assertTrue(self.can_reach_location("First Pickup - COMPASS"), "COMPASS First Pickup should be reachable after having ")

    def test_can_craft_electromagnet(self):
        self.collect_by_name([ELECTROMAGNET, COMPASS, BATTERY_PACK, WORKSHOP, CLOSET, BEDROOM])
        self.assertTrue(self.can_reach_location("First Pickup - Electromagnet"), "Electromagnet should be reachable after having the required items")

    def test_can_craft_burning_glass(self):
        self.collect_by_name([BURNING_GLASS, WORKSHOP, MAGNIFYING_GLASS, LIBRARY, METAL_DETECTOR])
        self.assertTrue(self.can_reach_location("First Pickup - Burning Glass"), "Burning Glass should be reachable after having the required items")

    def test_bunk_rooms_have_same_item(self):
        from Fill import distribute_items_restrictive
        distribute_items_restrictive(self.multiworld)
        loc1 = self.world.get_location(FIRST_DRAFT_BUNK_ROOM).item
        loc2 = self.world.get_location(FIRST_DRAFT_BUNK_ROOM_2).item
        self.assertIsNotNone(loc1, "First Draft - Bunk Room should have an item")
        self.assertIsNotNone(loc2, "First Draft - Bunk Room 2 should have an item")
        self.assertEqual(loc1.name, loc2.name, "First Draft - Bunk Room and First Draft - Bunk Room 2 should have the same item") # type: ignore