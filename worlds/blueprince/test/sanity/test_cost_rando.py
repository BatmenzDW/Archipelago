
from ...options import GoalType, CostRando
from ...test import BluePrinceTestBase
from ...constants import *

class TestCostRandoShuffle(BluePrinceTestBase):
    options = {
        "cost_rando": CostRando.option_shuffle,
        "goal_type": GoalType.option_room46,
        "starting_room_amount": 3,
    }

    def test_shuffled(self):
        prices = self.world.shop_item_prices
        print(prices)
        for item in ["Upgrade Disk", COMPASS, MAGNIFYING_GLASS, METAL_DETECTOR, RUNNING_SHOES, SALT_SHAKER, SHOVEL, SLEDGE_HAMMER, SLEEPING_MASK]:
            self.assertTrue(f"{COMMISSARY} - {item}" in prices)

        for item in [CHRONOGRAPH, EMERALD_BRACELET, MASTER_KEY, MOON_PENDANT, ORNATE_COMPASS, SILVER_SPOON]:
            self.assertTrue(f"{SHOWROOM} - {item}" in prices)

class TestCostRandoRandomize(BluePrinceTestBase):
    options = {
        "cost_rando": CostRando.option_randomize,
        "cost_min_percent": 50,
        "cost_max_percent": 200,
        "goal_type": GoalType.option_room46,
        "starting_room_amount": 3,
    }

    def test_randomized(self):
        prices = self.world.shop_item_prices
        print(prices)
        for item in ["Upgrade Disk", COMPASS, MAGNIFYING_GLASS, METAL_DETECTOR, RUNNING_SHOES, SALT_SHAKER, SHOVEL, SLEDGE_HAMMER, SLEEPING_MASK]:
            self.assertTrue(f"{COMMISSARY} - {item}" in prices)

        for item in [CHRONOGRAPH, EMERALD_BRACELET, MASTER_KEY, MOON_PENDANT, ORNATE_COMPASS, SILVER_SPOON]:
            self.assertTrue(f"{SHOWROOM} - {item}" in prices)