from Underfall.Engine.UI import ui_element
from Underfall.Engine.UI import text_box
from Underfall.Engine import viewports

from Underfall.Engine.UI import dialogue_box

class UIManager:
    def __init__(self):
        self.__currentLoadedUIElements: list[ui_element.UIElement] = []
        self.__currentLoadedTextBoxes: list[text_box.TextBox] = []

    def call_everyFrameFunction_OnAllUIElements(self):
        list(map(lambda uiElement: uiElement.everyFrameFunction(), self.__currentLoadedUIElements))

    def addUIElement(self, uiElement: ui_element.UIElement):
        self.__currentLoadedUIElements.append(uiElement)

    def addTextBox(self, textBox: text_box.TextBox):
        self.__currentLoadedTextBoxes.append(textBox)

    def drawUIElementsIntoViewport(self, viewport: viewports.Viewport):
        element: ui_element.UIElement
        for element in self.__currentLoadedUIElements:
            if element.enabled:
                viewport.blitPygameSurfaceIntoViewport(element.pygameSurface, element.position, element.size, True)