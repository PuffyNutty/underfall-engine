# Vector1.py
#
# Vector1 is a container for a single value (usually a number). We define various different Vector1 types
#   to specify different units, allowing for more readable code.
#
# CODE EXAMPLE:
#   # This is really unreadable. Move at 10 what? Meters per second? Apples? Bananas?
#   moveAtSpeed(10)
#
#   # Better. I now know that it's world tiles per second we're moving at.
#   moveAtSpeed(Vector1.WorldTilesPerSecond(10))


import math

class Vector1:
    def __init__(self, value):
        self.__value = value

    @property
    def value(self):
        return self.__value
    

class WorldTilesPerSecond(Vector1):
    def __init__(self, tilesPerSecond: float):
        super().__init__(tilesPerSecond)

class Pixels(Vector1):
    def __init__(self, pixels: int):
        super().__init__(pixels)

class Seconds(Vector1):
    def __init__(self, pixels: int):
        super().__init__(pixels)

class SpriteAnimationIndex(Vector1):
    def __init__(self, value):
        super().__init__(value)

class Z_Index(Vector1):
    def __init__(self, value):
        super().__init__(value)

class CharactersPerSecond(Vector1):
    def __init__(self, value):
        super().__init__(value)