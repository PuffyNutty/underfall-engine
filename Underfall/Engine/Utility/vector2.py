# Vector2.py
#
# A Vector2 can hold two values (usually numbers). We define various different Vector2 types to specify
#   different units, allowing for more readable code.
#
# CODE EXAMPLE:
#   # This is really unreadable. 2 and 3 of what? Pixels? Apples? Bananas?
#   moveToPosition(2, 3)
#
#   # That's better. I now know that it's 2 world tiles across and 3 world tiles down.
#   moveToPosition(Vector2.WorldTiles(2, 3))
#
# Also, in order to add two vectors, you need to perform separate addition operations on both the x and
#   y coordinates. Python has no built-in SIMD instructions, so vector arithmetic is slow. yay.
# I love python I love python I love python I love python I love python I love python I love python

class Vector2:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    @property
    def x(self):
        return self.__x
    @x.setter
    def x(self, newX):
        self.__x = newX
    
    @property
    def y(self):
        return self.__y
    @y.setter
    def y(self, newY):
        self.__y = newY
    



class WorldTiles(Vector2):
    def __init__(self, xPos: float, yPos: float):
        super().__init__(xPos, yPos)


class Pixels(Vector2):
    def __init__(self, length: int, width: int):
        super().__init__(length, width)


class WindowSizeRatio(Vector2):
    def __init__(self, length: float, width: float):
        super().__init__(length, width)


class ViewportSizeRatio(Vector2):
    def __init__(self, length: float, width: float):
        super().__init__(length, width)

class Direction(Vector2):
    def __init__(self, x: float, y: float):
        super().__init__(x, y)