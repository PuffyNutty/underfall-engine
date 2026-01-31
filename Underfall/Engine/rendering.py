# Renderer.py
#
# When you want to render an element (preferably a viewport), you add a command to the renderer's draw 
#   queue. Then, upon calling the draw() method, the renderer will iterate through the draw queue in the
#   order the commands were added, and render them each one by one, atop each other.
#
# CODE EXAMPLE:
#   myViewport = Viewport.Viewport()               # Initialise the first viewport.
#   myViewport2 = Viewport.Viewport()              # Initialise the second viewport.
#
#   # draw all elements into the viewports
#
#   myRenderer = Renderer.Renderer()               # Initialise a new Renderer object.
#   myRenderer.addViewportToDrawQueue(myViewport)  # Add the first viewport to the draw queue.
#   myRenderer.addViewportToDrawQueue(myViewport2) # The second viewport will be rendered over the first. If one of these viewport's pixels is overlapping the previous, and does not have any transparency, the pixel behind will not be visible.
#   myRenderer.draw()                              # The renderer will draw the viewport in the order they were added to the draw queue.

import pygame

from Underfall import config
from Underfall.Engine.UI import text_box
from Underfall.Engine import viewports
from Underfall.Engine.Utility import vector1

class Renderer:
    def __init__(self):
        self.__drawQueue: list = []

    def addViewportToDrawQueue(self, viewport: viewports.Viewport):
        self.__drawQueue.append([viewport.pygameSurface, viewport.topLeftPositionPixels.x, viewport.topLeftPositionPixels.y])
        self.__renderTextInsideViewport(viewport)
        for childViewport in viewport.childViewports:
            self.addViewportToDrawQueue(childViewport)

    def draw(self):
        surface = pygame.display.get_surface()
        surface.fill(config.BACKGROUND_COLOR)
        for element in self.__drawQueue:
            surface.blit(element[0], (element[1], element[2])) 
        self.__drawQueue.clear()
        pygame.display.flip()
    
    def __renderTextInsideViewport(self, viewport: viewports.Viewport):
        textBoxList: list[text_box.TextBox] = viewport.textBoxList
        textBox: text_box.TextBox
        for textBox in textBoxList:
            if not textBox.enabled:
                continue
            textContent: str = textBox.text
            isAntiAliased = False
            textColor: pygame.color = (255, 255, 255)
            backgroundColor = None
            textBoxWidth = vector1.Pixels(int(viewport.sizePixels.x * textBox.size.x))
            textBoxHeight = vector1.Pixels(int(viewport.sizePixels.y * textBox.size.y))
            textImage: pygame.Surface = textBox.font.render(textContent, isAntiAliased, textColor, backgroundColor, textBoxWidth.value)
            textBoxTopLeftX = vector1.Pixels(viewport.sizePixels.x * textBox.topLeftPosition.x + viewport.topLeftPositionPixels.x)
            textBoxTopLeftY = vector1.Pixels(viewport.sizePixels.y * textBox.topLeftPosition.y + viewport.topLeftPositionPixels.y)
            if textBox.textIsCenteredHorizontally:
                textBoxTopLeftX = vector1.Pixels(textBoxTopLeftX.value + (textBoxWidth.value - textImage.width) / 2)
            if textBox.textIsCenteredVertically:
                textBoxTopLeftY = vector1.Pixels(textBoxTopLeftY.value + (textBoxHeight.value - textImage.height) / 2)
            self.__drawQueue.append([textImage, int(textBoxTopLeftX.value), int(textBoxTopLeftY.value)])
    