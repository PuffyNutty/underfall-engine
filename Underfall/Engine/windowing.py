# Window.py
#
# This file is useless and is purely for aesthetic purposes. Essentially, it abstracts the pygame.display
#   object into a property of this 'Window' class. That's it.
# Wait no it also stores the window's dimensions in pixels, which, when the window is resized, can be
#   updated using the updateSizeProperties() method. The Window's pixel dimensions can then be used for
#   scaling rendered elements to proportion.
#
# CODE EXAMPLE:
#   myWindow = Window.Window()                           # Initialise a new Window object.
#   myWindow.setLengthAndWidth(Vector2.Pixels(500, 500)) # Set the window's size on the desktop to 500x500 pixels.
#   myWindow.setTitle("Wow look a window")               # Set the caption that appears above the window on the desktop.
#
#   # Let's say the user just resized the window on the desktop. Now, the 500x500 window size is no longer accurate.
#
#   myWindow.updateSizeProperties()                      # Update the 500x500 pixel size we defined earlier to the window's new resized dimensions.

import pygame

from Underfall.Engine.Utility import vector2
from Underfall.Engine import viewports


class Window:
    def __init__(self):
        self.__pygameDisplaySurface: pygame.Surface = None
        self.__size: vector2.Pixels = vector2.Pixels(100, 100)
        self.__isFullscreen: bool = False
        self.__rootViewport: viewports = viewports.Viewport()
    
    def setLengthAndWidth(self, windowSize: vector2.Pixels):
        self.__size.x = windowSize.x
        self.__size.y = windowSize.y
        self.__pygameDisplaySurface = pygame.display.set_mode((windowSize.x, windowSize.y), pygame.RESIZABLE)
        self.__rootViewport.setSize(vector2.WindowSizeRatio(1, 1))

    def updateSizeProperties(self):
        newWindowSize = pygame.display.get_window_size()
        self.__size.x = newWindowSize[0]
        self.__size.y = newWindowSize[1]

    def setTitle(self, title: str):
        pygame.display.set_caption(title)

    def setFullScreen(self, trueOrFalse: bool):
        if trueOrFalse == True:
            self.__pygameDisplaySurface = pygame.display.set_mode((500, 500), pygame.FULLSCREEN)
            self.__isFullscreen = True
        else:
            self.__pygameDisplaySurface = pygame.display.set_mode((500, 500), pygame.RESIZABLE)
            self.__isFullscreen = False

    @property
    def pygameDisplaySurface(self):
        return self.__pygameDisplaySurface
    
    @property
    def pygameDisplay(self):
        return pygame.display
    
    @property
    def rootViewport(self):
        return self.__rootViewport

    @property
    def sizePixels(self):
        return self.__size
    
    @property
    def isFullscreen(self):
        return self.__isFullscreen