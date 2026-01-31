# WorldCamera.py
#
# A WorldCamera instance observes all world elements in its view, and may draw their surfaces/sprites
#   into a viewport.
#
# CODE EXAMPLE:
#   myWorld = World.World()                             # Initialse a new World() that the camera will observe
#   myPlayer = WorldEntities.Player()                   # Initialise an entity for the camera to track.
#   myViewport = Viewport.Viewport()                    # Initialise a Viewport() for the camera to render onto.
#
#   myCamera = WorldCamera.WorldCamera()                 # Initialise a new WorldCamera.
#   myCamera.setWorld(myWorld)                           # Set the world to observe.
#   myCamera.setViewSize(Vector2.WorldTiles(10, 5))      # myCamera can see a total area of 10x5 tiles.
#   myCamera.setEntityToTrack(myPlayer)                  # Camera will constantly follow myPlayer
#   myCamera.drawVisibleElementsIntoViewport(myViewport) # Draw everything in a 10x5 region centered on the player into a Viewport.

import math

import pygame

from Underfall.Engine.Utility import vector2
from Underfall.Engine import world_entity
from Underfall.Engine import worlds
from Underfall.Engine import viewports


class WorldCamera:
    def __init__(self):
        self.__worldPosition = vector2.WorldTiles(0, 0)
        self.__viewSize = vector2.WorldTiles(10, 10)
        self.__world: worlds.World = None

    # I'm not gonna bother explaining this function. It's wack.
    def __floorToNextLowestHalfInteger(self, number):
        if math.floor(number) + 0.5 == number:
            print("yeet")
            return number
        return math.ceil(number - 0.5) - 0.5

    def setWorld(self, world: worlds.World):
        self.__world = world

    def setEntityToTrack(self, entity: world_entity.WorldEntity):
        self.__worldPosition = entity.position

    def setViewSize(self, viewSize: vector2.WorldTiles):
        self.__viewSize.x = viewSize.x
        self.__viewSize.y = viewSize.y

    # All the math you see in this function is to convert the tile's position/size in the world to a ratio of the viewport relative to the camera.
    def drawVisibleElementsIntoViewport(self, viewport: viewports.Viewport, drawEntityHitBoxes: bool):
        halfViewX: float = self.__viewSize.x/2
        halfViewY: float = self.__viewSize.y/2

        # Check if camera has exceeded the far positive XY edge of the loading zone. If so, translate the camera to the negative direction such that it cannot see past the edges.
        xMin: float = min(self.__worldPosition.x - halfViewX, self.__world.farCornerCoordinatesOfLoadingZone.x - self.__viewSize.x)
        yMin: float = min(self.__worldPosition.y - halfViewY, self.__world.farCornerCoordinatesOfLoadingZone.y - self.__viewSize.y)
        # In case the camera hadn't exceeded the far edge, we'd still need to check if it drops below (0, 0). If any of the xMin or yMin values above are negative, set them to 0 instead.
        xMin: float = max(xMin, 0)
        yMin: float = max(yMin, 0)
        # Add the view size to the min coords to get the max coords.
        xMax: float = xMin + self.__viewSize.x
        yMax: float = yMin + self.__viewSize.y

        # Draw Tiles in view
        tileViewportSize = vector2.ViewportSizeRatio(1/self.__viewSize.x, 1/self.__viewSize.y) # Each tile occupies an equally-sized region in the camera's view.
        for y in range(math.floor(yMin), math.ceil(yMax)):
            for x in range(math.floor(xMin), math.ceil(xMax)):
                currentTile = self.__world.getTileAtWorldPos(vector2.WorldTiles(x, y))
                if not (currentTile.sprite == None):
                    tileViewportPos = vector2.ViewportSizeRatio((x-xMin)*tileViewportSize.x, (y-yMin)*tileViewportSize.y)
                    viewport.blitPygameSurfaceIntoViewport(currentTile.sprite, tileViewportPos, tileViewportSize, cacheSurfaceAfterScaling=True)
        # Draw Entities (This draws all loaded entities even if they arent in view. Ik its bad for perforamnce) (I'll fix it later) (lol no I wont)
        for worldEntity in self.__world.currentlyLoadedEntities:
            if not (worldEntity.currentSprite == None):
                entityPos: vector2.WorldTiles = worldEntity.position
                entitySpriteWorldPos =     vector2.WorldTiles(entityPos.x + worldEntity.spriteTopLeftCornerOffsetFromPosition.x, entityPos.y + worldEntity.spriteTopLeftCornerOffsetFromPosition.y)
                entitySpriteViewportPos =  vector2.ViewportSizeRatio((entitySpriteWorldPos.x-xMin)/self.__viewSize.x, (entitySpriteWorldPos.y-yMin)/self.__viewSize.y)
                entitySpriteViewportSize = vector2.ViewportSizeRatio(worldEntity.spriteSizeInWorld.x*tileViewportSize.x, worldEntity.spriteSizeInWorld.y*tileViewportSize.y)
                viewport.blitPygameSurfaceIntoViewport(worldEntity.currentSprite, entitySpriteViewportPos, entitySpriteViewportSize, cacheSurfaceAfterScaling=True)
        # We may optionally draw hitboxes after all world entities have been rendered.
        if drawEntityHitBoxes == True:
            for worldEntity in self.__world.currentlyLoadedEntities:
                entityPos: vector2.WorldTiles = worldEntity.position
                hbSize: vector2.WorldTiles = worldEntity.hitBoxSizeInWorld
                hbPosOffset: vector2.WorldTiles = worldEntity.hitBoxTopLeftOffsetFromPosition
                hbPos = vector2.ViewportSizeRatio(entityPos.x + hbPosOffset.x, entityPos.y + hbPosOffset.y)
                hitBoxViewportSize = vector2.WorldTiles(hbSize.x*tileViewportSize.x, hbSize.y*tileViewportSize.y)
                hitBoxViewportPos = vector2.WorldTiles((hbPos.x - xMin)*tileViewportSize.x, (hbPos.y - yMin)*tileViewportSize.y)
                rectSurface = pygame.Surface((1, 1), pygame.SRCALPHA)
                rectSurface.fill(pygame.Color(255, 0, 0, 125))
                viewport.blitPygameSurfaceIntoViewport(rectSurface, hitBoxViewportPos, hitBoxViewportSize, cacheSurfaceAfterScaling=False)
