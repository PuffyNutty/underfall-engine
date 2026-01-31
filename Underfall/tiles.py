# Tiles.py
#
# Tiles are the building blocks of a loading zone, that don't serve any functional purpose other than
#   collision and design.

import pygame

from Underfall.Engine.Utility import vector2
from Underfall.Engine import sprite_sheet

class TileDescription():
    def __init__(self):
        self.name: str = "Uninitialised Tile"
        self.sprite: pygame.Surface = None
        self.entitiesCanWalkThrough: bool = False

    def setSprite(self, pygameSurface: pygame.Surface):
        self.sprite = pygameSurface

tileSprites = sprite_sheet.SpriteSheet("Underfall/SpriteSheets/Tiles.png")

class __TileNothing(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Nothing"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 0), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileNothing = __TileNothing()

class __TileGrass(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Grass"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 16), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = True
tileGrass = __TileGrass()

class __TileBrick(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Brick"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 32), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileBrick = __TileBrick()

class __TileStoneBrick(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Stone Brick"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 48), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileStoneBrick = __TileStoneBrick()

class __TileTopLog(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Top Log"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 64), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileTopLog = __TileTopLog()

class __TileLog(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Log"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 80), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileLog = __TileLog()

class __TileWindow(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Window"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 96), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileWindow = __TileWindow()

class __TileRoof(TileDescription):
    def __init__(self):
        super().__init__()
        self.name = "Roof"
        self.sprite = tileSprites.getRegionFromSpriteSheet(regionTopLeftPos=vector2.Pixels(0, 112), regionLengthWidth=vector2.Pixels(16, 16))
        self.entitiesCanWalkThrough = False
tileRoof = __TileRoof()