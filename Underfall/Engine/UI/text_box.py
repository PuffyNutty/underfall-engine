import pygame

from Underfall.Engine.Utility import vector1
from Underfall.Engine.Utility import vector2

class TextBox:
    def __init__(self):
        self.enabled = False
        self.__text = "Text Label"
        self.__textColor = pygame.Color(255, 255, 255)
        defaultFontSize = vector1.Pixels(16)
        self.__font: pygame.Font = pygame.font.SysFont("Arial", defaultFontSize.value)
        self.__size = vector2.ViewportSizeRatio(0.2, 0.3)
        self.__position = vector2.ViewportSizeRatio(0.5, 0.5)
        self.__textIsCenteredHorizontally = False
        self.__textIsCenteredVertically = False

    def setText(self, text: str):
        self.__text = text

    def setTextColor(self, textColor: pygame.Color):
        self.__textColor = textColor

    def setFont(self, font: pygame.Font):
        self.__font = font

    def setSize(self, size: vector2.ViewportSizeRatio):
        self.__size = size
    
    def setPosition(self, position: vector2.ViewportSizeRatio):
        self.__position = position

    def setIsCenteredHorizontally(self, isCenteredHorizontally: bool):
        self.__textIsCenteredHorizontally = isCenteredHorizontally

    def setIsCenteredVertically(self, isCenteredVertically: bool):
        self.__textIsCenteredVertically = isCenteredVertically

    @property
    def text(self):
        return self.__text
    
    @property
    def textColor(self):
        return self.__textColor
    
    @property
    def font(self):
        return self.__font
    
    @property
    def size(self):
        return self.__size
    
    @property
    def topLeftPosition(self):
        return self.__position
    
    @property
    def textIsCenteredHorizontally(self):
        return self.__textIsCenteredHorizontally

    @property
    def textIsCenteredVertically(self):
        return self.__textIsCenteredVertically