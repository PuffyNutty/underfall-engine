from Underfall.Engine import world_entity
from Underfall.Engine import loading_zone
from Underfall.Engine.Utility import vector2

class LoadingZoneTrigger(world_entity.WorldEntity):
    def __init__(self, world):
        super().__init__(world)
        self.name = "Loading Zone Trigger"
        self.__exitLoadingZone: loading_zone.LoadingZone = None
        self.__exitPlayerPos: vector2.WorldTiles = vector2.WorldTiles(0, 0)
        self.hitBoxSizeInWorld = vector2.WorldTiles(1, 1)
        self.hitBoxTopLeftOffsetFromPosition = vector2.WorldTiles(0, 0)

    def setExitLoadingZone(self, loadingZone: loading_zone.LoadingZone):
        self.__exitLoadingZone = loadingZone

    def setExitPlayerPos(self, exitPlayerPos: vector2.WorldTiles):
        self.__exitPlayerPos.x = exitPlayerPos.x
        self.__exitPlayerPos.y = exitPlayerPos.y

    def onCollisionFunction(self, hit: world_entity):
        if hit.name == "Player":
            self.world.loadZone(self.__exitLoadingZone)
            player: world_entity
            for player in self.world.getListOfEntitiesWithName("Player"):
                player.setPosition(self.__exitPlayerPos)