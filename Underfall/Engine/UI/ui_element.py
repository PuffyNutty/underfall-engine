import pygame

from Underfall.Engine.Utility import vector2

class UIElement:
    def __init__(self):
        self.enabled = True
        self.pygameSurface = pygame.Surface((5, 5))
        self.size = vector2.ViewportSizeRatio(0.25, 0.25)
        self.position = vector2.ViewportSizeRatio(0, 0)