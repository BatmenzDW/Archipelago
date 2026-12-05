
import typing

from ....AutoWorld import call_all

from BaseClasses import Location, MultiWorld, CollectionState, Item

from ...options import GoalType, ItemLogicMode
from ...test import BluePrinceTestBase
from ...data_rooms import rooms, core_rooms
from ... import data_rooms, data_other_locations
from ...constants import *

class TestDraftSanity(BluePrinceTestBase):
    options = {
        "room_draft_sanity": True,
        "goal_type": GoalType.option_room46,
        "starting_room_amount": 3,
    }

    # This is here to print region rules for debugging
    # def test_fail_and_print_region_rule(self) -> None:
    #     print(self.multiworld.worlds[self.player].get_region("Bedroom").entrances[0].access_rule)
    #     self.assertTrue(False)

    def test_no_duplicate_starting_rooms(self) -> None:
        counts = {}
        for room in self.multiworld.worlds[self.player].starting_rooms:
            counts[room] = counts.get(room, 0) + 1
        for room, count in counts.items():
            self.assertEqual(count, 1, f"Starting room {room} appears {count} times, but should only appear once")

    def test_room_requires_path(self) -> None:
        self.assertFalse(self.can_reach_region(HER_LADYSHIPS_CHAMBER))
        self.collect_by_name(HER_LADYSHIPS_CHAMBER)
        print(self.multiworld.worlds[self.player].get_region(HER_LADYSHIPS_CHAMBER).entrances[0].access_rule.explain_str(self.multiworld.state)) # type: ignore
        # self.assertFalse(self.can_reach_region("Her Ladyship's Chamber"))
        self.collect_by_name([HALLWAY, BEDROOM, SECURITY, COURTYARD])
        self.assertTrue(self.can_reach_region(HER_LADYSHIPS_CHAMBER), "Should be able to reach Her Ladyship's Chamber after collecting enough rooms")

    def test_starting_room_count(self) -> None:
        self.assertFalse(self.multiworld.state.has(CLOSET, self.player, 2), "Should not have more than 1 Closet in inventory")

        n = 0
        for room in rooms:
            if room in core_rooms:
                continue
            if n <= self.options["starting_room_amount"] and self.multiworld.state.has(room, self.player):
                n += 1
                continue

            self.assertFalse(self.multiworld.state.has(room, self.player), f"Should not have {room} in inventory at the start of the game")
        # self.assertFalse(self.multiworld.state.has("Progressive Classroom", self.player))

    def test_progressive_classroom(self) -> None:
        self.collect_all_but(["Progressive Classroom"])
        for cnum in range(1, 10):
            current = f"{CLASSROOM} {cnum}" if cnum < 9 else CLASSROOM_EXAM

            self.assertFalse(self.can_reach_region(current))
            self.collect(data_rooms.progressive_classroom[cnum - 1])
            self.debug_print_regions_items_locations(True)
            self.assertTrue(self.can_reach_region(current), f"Should be able to reach {current} after collecting {cnum} Progressive Classrooms")

    def test_can_reach_showroom_items_with_money(self):
        self.collect_by_name([SHOWROOM])
        self.assertTrue(self.can_reach_region(SHOWROOM), "Showroom should be reachable after having the Showroom item")
        self.assertFalse(self.can_reach_location("First Pickup - MASTER KEY"), "MASTER KEY First Pickup should not be reachable without having the required money from more rooms/items")
        self.collect_by_name([VAULT, CASINO, TOMB, RUMPUS_ROOM, OFFICE, SERVANTS_QUARTERS, MAIDS_CHAMBER])
        print(self.multiworld.get_location("First Pickup - MASTER KEY", self.player).access_rule.explain_str(self.multiworld.state)) # type: ignore
        self.assertTrue(self.can_reach_location("First Pickup - MASTER KEY"), "MASTER KEY First Pickup should be reachable after collecting money from more rooms/items")

    #  Copied here for debugging. This is run by the base class, but its easier to debug with it here
    def test_fill(self):
        """Generates a multiworld and validates placements with the defined options"""
        if not (self.run_default_tests and self.constructed):
            return
        from Fill import distribute_items_restrictive

        # basically a shortened reimplementation of this method from core, in order to force the check is done
        def fulfills_accessibility() -> bool:
            locations = list(self.multiworld.get_locations(1))
            state = CollectionState(self.multiworld)
            while locations:
                sphere: typing.List[Location] = []
                for n in range(len(locations) - 1, -1, -1):
                    if locations[n].can_reach(state):
                        sphere.append(locations.pop(n))
                
                # print(f"{[str(loc) for loc in sphere]}")
                if not sphere:
                    self.assertTrue(state.can_reach_region(SECRET_GARDEN, 1))
                    self.assertTrue(state.can_reach_region(ROOM_8, 1))
                    for room in data_other_locations.directory_rooms:
                        if room not in [GIFT_SHOP, TREASURE_TROVE, TROPHY_ROOM, BOOKSHOP]:
                            self.assertTrue(state.has(room, self.player), f"Expected to have {room} in inventory for player {self.player}")
                self.assertTrue(sphere or self.multiworld.worlds[1].options.accessibility == "minimal",
                                f"Unreachable locations: {locations}")
                if not sphere:
                    break
                for location in sphere:
                    if location.item:
                        state.collect(location.item, True, location)
            return self.multiworld.has_beaten_game(state, self.player)

        with self.subTest("Game", game=self.game, seed=self.multiworld.seed):
            distribute_items_restrictive(self.multiworld)
            call_all(self.multiworld, "post_fill")
            self.assertTrue(fulfills_accessibility(), "Collected all locations, but can't beat the game.")
            placed_items = [loc.item for loc in self.multiworld.get_locations() if loc.item and loc.item.code]
            self.assertLessEqual(len(self.multiworld.itempool), len(placed_items),
                                 "Unplaced Items remaining in itempool")