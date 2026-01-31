# Collisions.py

from Underfall.Engine.Utility import vector2

def rectsAreColliding(pos0: vector2.WorldTiles, size0: vector2.WorldTiles, pos1: vector2.WorldTiles, size1: vector2.WorldTiles) -> bool:
    r0LeftEdge   = pos0.x
    r0RightEdge  = pos0.x + size0.x
    r0TopEdge    = pos0.y
    r0BottomEdge = pos0.y + size0.x
    r1LeftEdge   = pos1.x
    r1RightEdge  = pos1.x + size1.x
    r1TopEdge    = pos1.y
    r1BottomEdge = pos1.y + size1.y
    return (r0RightEdge > r1LeftEdge) and (r0LeftEdge < r1RightEdge) and (r0BottomEdge > r1TopEdge) and (r0TopEdge < r1BottomEdge)