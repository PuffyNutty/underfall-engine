# SpriteSheet.py
#
# Sprite sheets are large .png files containing various smaller images (sprites) at different regions
#   within. For instance, a 100x100 pixel sprite might have its top-left corner located 50 pixels across
#   from the sprite sheet's top-left origin, and 50 pixels down from said origin. To access that specific
#   sprite, you just need to specify the coordinates of the top left corner (50, 50), and the size
#   (100, 100)
#
# CODE EXAMPLE:
#   mySpriteSheet = SpriteSheet.SpriteSheet()                                     # Initialise a new sprite sheet.
#   spritePosition = Vector2.Pixels(50, 50)                                       # Top-left is at 50 pixels down and across from origin
#   spriteSize = Vector2.Pixels(100, 100)                                         # Length and width encompasses 100 pixels each.
#   mySprite = mySpriteSheet.getRegionFromSpriteSheet(spritePosition, spriteSize) # 'mySprite' is a pygame surface

import pygame

from Underfall.Engine.Utility import vector2

class SpriteSheet:
    def __init__(self, pathToSpriteSheet: str):
        self.__spriteSheet: pygame.Surface = pygame.image.load(pathToSpriteSheet).convert_alpha()

    def getRegionFromSpriteSheet(self, regionTopLeftPos: vector2.Pixels, regionLengthWidth: vector2.Pixels) -> pygame.Surface:
        sprite = self.__spriteSheet.subsurface(pygame.Rect(regionTopLeftPos.x, regionTopLeftPos.y, regionLengthWidth.x, regionLengthWidth.y))
        return sprite