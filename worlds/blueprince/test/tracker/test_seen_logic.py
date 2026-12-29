
from ...options import GoalType
from ...test import BluePrinceTestBase
from ...constants import *

class TestSeenLogic(BluePrinceTestBase):
    options = {
        "room_draft_sanity": True,
        "goal_type": GoalType.option_room46,
        "starting_room_amount": 3,
    }

    def collect_glitches_item(self) -> None:
        self.collect(self.world.create_item(self.world.glitches_item_name))

    def test_throne_room_seen_as_goal_path(self) -> None:
        # TODO: having glitches item needs to turn on all logic mode flags
        self.collect_all_but([THRONE_ROOM, "The Foundation", "SLEDGE HAMMER", "Pump Room", "North Lever Access", "MICROCHIP 1"])
        self.assertFalse(self.can_reach_location("Inner Sanctum North Lever"))
        self.assertFalse(self.can_reach_location("Throne Room North Lever"))
        self.assertFalse(self.can_reach_region(ROOM_46))
        self.collect_by_name(THRONE_ROOM)
        self.assertFalse(self.can_reach_location("Inner Sanctum North Lever"))
        self.assertFalse(self.can_reach_location("Throne Room North Lever"))
        self.assertFalse(self.can_reach_region(ROOM_46))
        self.collect_glitches_item()
        print(self.multiworld.worlds[self.player].get_region(THRONE_ROOM).entrances[0].access_rule.explain_str(self.multiworld.state)) # type: ignore
        self.assertTrue(self.can_reach_region(ROOM_46))

    def test_throne_room_seen_as_goal_path2(self) -> None:
        # TODO: having glitches item needs to turn on all logic mode flags
        self.collect_all_but([THRONE_ROOM, "The Foundation", "SLEDGE HAMMER", "Pump Room", "North Lever Access", "MICROCHIP 1"])
        self.assertFalse(self.can_reach_location("Inner Sanctum North Lever"))
        self.assertFalse(self.can_reach_location("Throne Room North Lever"))
        self.assertFalse(self.can_reach_region(ROOM_46))
        self.collect_glitches_item()
        self.assertFalse(self.can_reach_location("Inner Sanctum North Lever"))
        self.assertFalse(self.can_reach_location("Throne Room North Lever"))
        self.assertFalse(self.can_reach_region(ROOM_46))
        self.collect_by_name(THRONE_ROOM)
        print(self.multiworld.worlds[self.player].get_region(THRONE_ROOM).entrances[0].access_rule.explain_str(self.multiworld.state)) # type: ignore
        self.assertTrue(self.can_reach_region(ROOM_46))

    # def test_fail(self) -> None:
    #     self.assertFalse(True)