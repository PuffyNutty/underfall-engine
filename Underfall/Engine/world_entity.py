# WorldEntities.py

import pygame
import math

from Underfall import config
from Underfall.Engine import sprite_sheet
from Underfall.Engine.Utility import vector2
from Underfall.Engine.Utility import vector1
from Underfall.Engine import worlds

entitySprites = sprite_sheet.SpriteSheet("Underfall/SpriteSheets/Entities.png")

class WorldEntity:
    def __init__(self, world: worlds.World):
        self.name: str = "Unnamed Entity"
        self.world: worlds.World = world
        self.position: vector2.WorldTiles =                              vector2.WorldTiles( 0.00,  0.00)
        self.currentSprite: pygame.Surface = None
        self.spriteSizeInWorld: vector2.WorldTiles =                     vector2.WorldTiles( 1.00,  1.00)
        self.spriteTopLeftCornerOffsetFromPosition: vector2.WorldTiles = vector2.WorldTiles(-0.50, -1.00)
        self.hitBoxSizeInWorld: vector2.WorldTiles =                     vector2.WorldTiles( 0.50,  0.50)
        self.hitBoxTopLeftOffsetFromPosition: vector2.WorldTiles =       vector2.WorldTiles(-0.25, -0.75)
        self.__canWalkThroughAllTiles: bool = False
        self.__deltaTime: float = 1 / config.FRAMES_PER_SECOND

    def getEntitySprite(self, spriteXinSheet, spriteYinSheet, spriteSheetLength, spriteSheetWidth):
        return entitySprites.getRegionFromSpriteSheet(vector2.Pixels(spriteXinSheet, spriteYinSheet), vector2.Pixels(spriteSheetLength, spriteSheetWidth))

    def everyFrameFunction(self):
        pass

    def onCollisionFunction(self, hit):
        pass

    def moveInDirectionAtSpeed(self, direction: vector2.Direction, speed: vector1.WorldTilesPerSecond):
        if direction.x == 0 and direction.y == 0:
            return # Terminate function if the direction vector does not point in any specific direction (x and y are both 0)
        normalisationConstant = 1/math.sqrt(direction.x**2 + direction.y**2)
        normalisedX = direction.x * normalisationConstant
        normalisedY = direction.y * normalisationConstant
        added_X_Pos = normalisedX * speed.value * self.__deltaTime
        added_Y_Pos = normalisedY * speed.value * self.__deltaTime
        new_X_Pos = self.position.x + added_X_Pos
        if self.__canWalkThroughAllTiles == True:
            new_X_Pos += added_Y_Pos
            return
        # Renormalise x pos so that if player is currently inside un-walk-through-able tile, their position gets either floored/ceiled so they hug the tile instead.
        if self.world.getTileAtWorldPos(vector2.WorldTiles(math.floor(new_X_Pos), math.floor(self.position.y))).entitiesCanWalkThrough == False:
            if direction.x < 0: # Moving Left
                new_X_Pos = math.ceil(new_X_Pos) + 0.01 # Add a small gap of 0.01 between the player and the wall, so the player is just barely next to it, but not inside.
            elif direction.x > 0: # Moving Right
                new_X_Pos = math.floor(new_X_Pos) - 0.01 # Same here, but subtract a small gap of 0.01 because the player is approaching from the negative direction
        new_Y_Pos = self.position.y + added_Y_Pos
        # Renormalise y pos so that if player is currently inside un-walk-through-able tile, their position gets either floored/ceiled so they hug the tile instead.
        if self.world.getTileAtWorldPos(vector2.WorldTiles(math.floor(new_X_Pos), math.floor(new_Y_Pos))).entitiesCanWalkThrough == False:
            if direction.y < 0: # Moving Up
                new_Y_Pos = math.ceil(new_Y_Pos) + 0.01
            elif direction.y > 0: # Moving Down
                new_Y_Pos = math.floor(new_Y_Pos) - 0.01
        self.setPosition(vector2.WorldTiles(new_X_Pos, new_Y_Pos))

    def setPosition(self, worldPosition: vector2.WorldTiles):
        self.position.x = worldPosition.x
        self.position.y = worldPosition.y