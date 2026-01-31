# Viewport.py
#
# Viewports are rectangular regions in the window that stay proportional to the window's pixel dimensions.
#   Each viewport can have pygame surfaces rendered into it, which will then be scaled to fit the window.
#   when drawing the viewport using a Renderer.
#
# CODE EXAMPLE:
#   myWindow = Window.Window()                                     # Initialise a new 'Window' object whose dimensions the viewport will scale with.
#   myRenderer = renderer.Renderer()
#
#   myViewport = Viewport.Viewport()                               # Initialise a new viewport.
#   myViewport.setWindow(myWindow)                                 # Set the window to scale the viewport's dimensions with.
#   myViewport.setTopLeftPosition(Vector2.WindowSizeRatio(0.2, 0)) # The viewport's top-left corner will be located 0.2 the window's length across, and 0.0 the window's height down.
#   myViewport.setSize(Vector2.WindowSizeRatio(0.8, 0))            # The viewport will be sized 0.8 the window's length, and 0 the window's height
#
#   myPygameSurface = pygame.Surface()                             # Create a new pygame surface to add into the viewport.
#   myViewport.blitPygameSurfaceIntoViewport(myPygameSurface)      # The pygame surface will be placed inside the viewport and scaled accordingly.
#   
#   myRenderer.addViewportToDrawQueue(myViewport)                  # Tell the renderer to render the viewport when the time comes.
#   myRenderer.draw()                                              # The renderer shall render all viewports in the draw queue.

import pygame

from Underfall.Engine.UI import text_box
from Underfall.Engine.Utility import vector2

class Viewport:
    def __init__(self):
        windowSurface = pygame.display.get_surface()
        self.__childViewports: dict["Viewport", "Viewport"] = {}
        self.__parentViewport: "Viewport" = None
        self.__positionPixels = vector2.Pixels(0, 0)
        self.__sizePixels = vector2.Pixels(windowSurface.get_width(), windowSurface.get_height())
        self.__position = vector2.ViewportSizeRatio(0, 0)
        self.__size = vector2.ViewportSizeRatio(1, 1)
        self.__viewSurface: pygame.Surface = pygame.Surface((self.__sizePixels.x, self.__sizePixels.y), pygame.SRCALPHA)
        self.__cachedSurfacesAfterScaling: dict = {}
        self.__textBoxes: list[text_box.TextBox] = []

    def __resizeSelfAndChildViewports(self):
        parentViewportSize = None
        parentViewportTopLeftPos = None
        if (self.__parentViewport == None):
            windowSurface = pygame.display.get_surface()
            parentViewportSize = vector2.Pixels(windowSurface.get_width(), windowSurface.get_height())
            parentViewportTopLeftPos = vector2.Pixels(0, 0)
        else:
            parentViewportSize = self.__parentViewport.sizePixels
            parentViewportTopLeftPos = self.__parentViewport.topLeftPositionPixels
        self.__positionPixels.x = parentViewportTopLeftPos.x + parentViewportSize.x * self.__position.x
        self.__positionPixels.y = parentViewportTopLeftPos.y + parentViewportSize.y * self.__position.y
        self.__sizePixels.x = parentViewportSize.x * self.__size.x
        self.__sizePixels.y = parentViewportSize.y * self.__size.y
        self.clearAllCachedSurfaces()
        self.__viewSurface = pygame.Surface((self.__sizePixels.x, self.__sizePixels.y), pygame.SRCALPHA)
        for viewport in self.__childViewports:
            viewport.__resizeSelfAndChildViewports()

    def addChildViewport(self, childViewport: "Viewport"):
        self.__childViewports[childViewport] = childViewport
        if not childViewport.parentViewport == self:
            childViewport.setParentViewport(self)

    def removeChildViewport(self, childViewport: "Viewport"):
        if childViewport in self.__childViewports:
            self.__childViewports.pop(childViewport)

    def setParentViewport(self, parentViewport: "Viewport"):
        if not self.__parentViewport == None:
            self.__parentViewport.removeChildViewport(self)
        self.__parentViewport = parentViewport
        parentViewport.addChildViewport(self)

    def setTopLeftPosition(self, positionRatio: vector2.ViewportSizeRatio):
        self.__position.x = positionRatio.x
        self.__position.y = positionRatio.y
        self.__resizeSelfAndChildViewports()

    def setSize(self, sizeRatio: vector2.ViewportSizeRatio):
        self.__size.x = sizeRatio.x
        self.__size.y = sizeRatio.y
        self.__resizeSelfAndChildViewports()

    def resize(self):
        self.__resizeSelfAndChildViewports()

    def blitPygameSurfaceIntoViewport(self, pygameSurface: pygame.Surface, position: vector2.ViewportSizeRatio, size: vector2.ViewportSizeRatio, cacheSurfaceAfterScaling: bool):
        surfacePosPixels = vector2.Pixels(0, 0)
        surfacePosPixels.x = self.__sizePixels.x * position.x
        surfacePosPixels.y = self.__sizePixels.y * position.y
        scaledSurface: pygame.Surface = self.__cachedSurfacesAfterScaling.get(pygameSurface, False)
        if not scaledSurface:
            surfaceSizePixels = vector2.Pixels(0, 0)
            surfaceSizePixels.x = self.__sizePixels.x * size.x+1 # Make tiles a little larger to remove black lines that may appear between tiles
            surfaceSizePixels.y = self.__sizePixels.y * size.y+1
            scaledSurface = pygame.transform.scale(pygameSurface, (surfaceSizePixels.x, surfaceSizePixels.y))
            if cacheSurfaceAfterScaling:
                self.__cachedSurfacesAfterScaling[pygameSurface] = scaledSurface
        self.__viewSurface.blit(scaledSurface, (surfacePosPixels.x, surfacePosPixels.y))
    
    def addTextboxToViewport(self, textBox: text_box.TextBox):
        self.__textBoxes.append(textBox)

    def clearAllCachedSurfaces(self):
        self.__cachedSurfacesAfterScaling.clear()

    @property
    def childViewports(self):
        return self.__childViewports
    
    @property
    def parentViewport(self):
        return self.__parentViewport

    @property
    def topLeftPositionPixels(self):
        return self.__positionPixels
    
    @property
    def sizePixels(self):
        return self.__sizePixels
    
    @property
    def pygameSurface(self):
        return self.__viewSurface
    
    @property
    def textBoxList(self):
        return self.__textBoxes

        