# Castle.py
#
# This file contains all loading zones inside the "Castle" region in the game.

from Underfall.Engine import loading_zone
from Underfall.Entities import ENTITY_UTILITY
from Underfall.Engine.Utility import vector2

TEST_ZONE = None
TEST_ZONE_2 = None

class __TEST_ZONE(loading_zone.LoadingZone):
    def __init__(self, world):
        super().__init__(world)
        self.tileMap = [
            "11111222221111",
            "11111222221111",
            "11111222221111",
            "11111222221111",
            "11111222221111",
            "11111222221111",
        ]
        testZone2LoadingZoneTrigger = ENTITY_UTILITY.LoadingZoneTrigger(world)
        testZone2LoadingZoneTrigger.setPosition(vector2.WorldTiles(4, 5))
        testZone2LoadingZoneTrigger.setExitLoadingZone(TEST_ZONE_2)
        testZone2LoadingZoneTrigger.setExitPlayerPos(vector2.WorldTiles(1, 2))
        self.entityList.append(testZone2LoadingZoneTrigger)
TEST_ZONE = __TEST_ZONE


class __TEST_ZONE_2(loading_zone.LoadingZone):
    def __init__(self, world):
        super().__init__(world)
        self.tileMap = [
            "1111111111111111111111",
            "1111777777111111111111",
            "1111244442111111111111",
            "1111256652111111111111",
            "1111333333111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
            "1111111111111111111111",
        ]
        testZoneLoadingZoneTrigger = ENTITY_UTILITY.LoadingZoneTrigger(world)
        testZoneLoadingZoneTrigger.setPosition(vector2.WorldTiles(16, 1))
        testZoneLoadingZoneTrigger.setExitLoadingZone(TEST_ZONE)
        testZoneLoadingZoneTrigger.setExitPlayerPos(vector2.WorldTiles(0, 2))
        self.entityList.append(testZoneLoadingZoneTrigger)
TEST_ZONE_2 = __TEST_ZONE_2