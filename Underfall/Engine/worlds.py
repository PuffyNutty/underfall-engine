# World.py
#
# A world is a 2D coordinate grid containing a loading zone (see LoadingZones.py), and several entities.
#
# To load a loading zone, first initialise a new World() object, then call the loadZone() method.
#
# Loading Zones are stored in the LoadingZones folder of the project directory. Each zone is defined
#   in sepcific files relating to where they appear in the game. For instance, a THRONE_ROOM would
#   appear in ZONE_CASTLE.py, so you would need to import that file and access it using
#   ZONE_CASTLE.THRONE_ROOM.
#
# Code Example:
#   myWorld = World()                                          # Initialise a new World() instance
#   myWorld.loadZone(ZONE_CASTLE.THRONE_ROOM)                  # Set the loading zone to the castle's throne room.
#   print(myWorld.getTileAtWorldPos(Vector2.WorldTiles(2,2 ))) # Outputs the tile at the world coordinates 2, 2

import pygame
import math

from Underfall import tiles
from Underfall.Engine import loading_zone
from Underfall.Engine.Utility import vector2
from Underfall.Engine.Utility import collisions

class World:
    def __init__(self):
        self.__currentLoadedTiles: list = []
        self.__currentLoadedEntities: list = []
        self.__staticEntities: list = []
        self.__listsOfEntitiesWithName: dict[str, list] = {} # Maps an entity type (e.g. Entity.Player to a list of Entity.Player() instances in the scene)
        self.__farCornerCoordinatesOfLoadingZone = vector2.WorldTiles(1, 1)
        self.__framesElapsed: int = 0

    def loadZone(self, loadingZoneEnum):
        self.__currentLoadedTiles.clear()
        self.__listsOfEntitiesWithName.clear()
        self.__currentLoadedEntities.clear()
        currentLoadingZone: loading_zone.LoadingZone = loadingZoneEnum(self) # loadingZoneEnum is a function that returns a __loadingZone object.
        tileMap = currentLoadingZone.tileMap
        numberOfYCoords = len(tileMap)
        numbersOfXCoords = []
        # Set self.__currentLoadedTiles to the tiles keyed by the loading zone's tile map.
        for y in range(numberOfYCoords):
            self.__currentLoadedTiles.append([])
            numbersOfXCoords.append(len(tileMap[y]))
            for x in range(numbersOfXCoords[y]):
                tileKeyAtCoordinate: str = tileMap[y][x]
                tileAtCoordinate = loading_zone.characterKeysCorrespondingToTiles[tileKeyAtCoordinate]
                self.__currentLoadedTiles[y].append(tileAtCoordinate)
        numbersOfXCoords.sort(reverse=True)
        self.__farCornerCoordinatesOfLoadingZone.x = numbersOfXCoords[0]
        self.__farCornerCoordinatesOfLoadingZone.y = numberOfYCoords
        #self.__currentLoadedEntities.extend(currentLoadingZone.entityList)
        list(map(self.addEntity, currentLoadingZone.entityList))
        list(map(self.addEntity, self.__staticEntities))

    def addEntity(self, entity):
        self.__currentLoadedEntities.append(entity)
        listOfExistingEntitiesOfThisType: list = self.__listsOfEntitiesWithName.get(entity.name, False)
        if not listOfExistingEntitiesOfThisType:
            self.__listsOfEntitiesWithName[entity.name] = [entity]
        else:
            listOfExistingEntitiesOfThisType.append(entity)

    def addStaticEntity(self, entity):
        self.__staticEntities.append(entity) # Static entities stay loaded even after the loading zone has changed.
        self.addEntity(entity)

    def getTileAtWorldPos(self, worldPos: vector2.WorldTiles) -> tiles.TileDescription:
        flooredX = math.floor(worldPos.x)
        flooredY = math.floor(worldPos.y)
        #if flooredX < 0 or flooredX > self.__farCornerCoordinatesOfCurrentLoadingZone.x or flooredY < 0 or flooredY > self.__farCornerCoordinatesOfCurrentLoadingZone.y:
        #    return Tiles.tileNothing
        if flooredY < 0 or flooredY > len(self.__currentLoadedTiles)-1:
            return tiles.tileNothing
        if flooredX < 0 or flooredX > len(self.__currentLoadedTiles[flooredY])-1:
            return tiles.tileNothing
        return self.__currentLoadedTiles[flooredY][flooredX]
    
    def pollCollisionsOnEntity(self, entity):
        for collidingEntity in self.__currentLoadedEntities:
            if entity == collidingEntity:
                continue # Skip if it's trying to compare the entity against itself.
            entityHitPos = vector2.WorldTiles(
                entity.position.x + entity.hitBoxTopLeftOffsetFromPosition.x,
                entity.position.y + entity.hitBoxTopLeftOffsetFromPosition.y
            )
            collidingEntityHitPos = vector2.WorldTiles(
                collidingEntity.position.x + collidingEntity.hitBoxTopLeftOffsetFromPosition.x,
                collidingEntity.position.y + collidingEntity.hitBoxTopLeftOffsetFromPosition.y
            )
            if collisions.rectsAreColliding(entityHitPos, entity.hitBoxSizeInWorld, collidingEntityHitPos, collidingEntity.hitBoxSizeInWorld):
                collidingEntity.onCollisionFunction(entity)

    def pollCollisionsOnAllEntities(self):
        list(map(self.pollCollisionsOnEntity, self.__currentLoadedEntities))

    def incrementFrameCounter(self):
        self.__framesElapsed += 1

    def getListOfEntitiesWithName(self, name: str) -> list:
        return self.__listsOfEntitiesWithName[name]


    @property
    def farCornerCoordinatesOfLoadingZone(self) -> vector2.WorldTiles:
        return self.__farCornerCoordinatesOfLoadingZone

    @property
    def currentlyLoadedTiles(self):
        return self.__currentLoadedTiles
    
    @property
    def currentlyLoadedEntities(self):
        return self.__currentLoadedEntities
    
    @property
    def framesElapsed(self):
        return self.__framesElapsed