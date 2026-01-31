# WARNING: THIS IS THE WORST CODE IN THE ENTIRE PROJECT. TURN BACK WHILE YOU STILL CAN

import pygame
import math

from Underfall.Engine.Utility import vector2
from Underfall.Engine.UI import ui_element
from Underfall.Engine.UI import text_box
from Underfall.Engine import dialogue_sequence
from Underfall.Engine import global_events
from Underfall.Engine import global_data

class DialogueBox(ui_element.UIElement):
    def __init__(self):
        super().__init__()
        self.enabled = False
        self.pygameSurface.fill(pygame.Color(0, 0, 0))
        self.pygameSurface.set_alpha(200)
        self.size = vector2.ViewportSizeRatio(0.8, 0.3)
        self.position = vector2.ViewportSizeRatio(0.1, 0.6)
        self.__visibleCharacters: int = 0
        self.__isTypingCharacters = False
        self.__currentPageNumber: int = 0
        self.__textBox = text_box.TextBox()
        self.__textBox.setIsCenteredVertically(True)
        self.__textBox.setSize(vector2.ViewportSizeRatio(0.45, 0.25))
        self.__textBox.setPosition(vector2.ViewportSizeRatio(0.2, 0.625))
        self.__currentDialogueSequence: dialogue_sequence.DialogueSequence = None
        self.__charactersPerFrame: float = 1 # Default typing speed. This can be a float value.
        self.__framesElapsedSinceTypingStart: int = 0

    def everyFrameFunction(self):
        # I hate this code with every fibre of my being... oh well.
        if global_events.performDialogueSequence.wasJustFired:
            global_data.isPerformingDialogueSequence = True
            self.enabled = True
            self.__textBox.enabled = True
            self.__visibleCharacters = 0
            self.__currentDialogueSequence = global_events.performDialogueSequence.listOfParametersPassedInWhenFiring[0]
            self.__charactersPerFrame = self.__currentDialogueSequence.typingSpeed.value * global_data.deltaTime
            self.__framesElapsedSinceTypingStart = 0
            self.__isTypingCharacters = True
            self.__currentPageNumber = 0
        elif not global_data.isPerformingDialogueSequence:
            return
        elif pygame.key.get_just_pressed()[pygame.K_z]:
            if not self.__isTypingCharacters:
                self.__currentPageNumber += 1
                self.__visibleCharacters = 0
                self.__framesElapsedSinceTypingStart = 0
                self.__isTypingCharacters = True
                if self.__currentPageNumber >= self.__currentDialogueSequence.numberOfPages:
                    global_data.isPerformingDialogueSequence = False
                    self.enabled = False
                    self.textBox.enabled = False
                    return
            else:
                self.__isTypingCharacters = False
        if not self.__isTypingCharacters:
            self.__visibleCharacters = len(self.__currentDialogueSequence.getTextOnPage(self.__currentPageNumber))
        else:
            self.__visibleCharacters = math.floor(self.__framesElapsedSinceTypingStart * self.__charactersPerFrame)
            self.__framesElapsedSinceTypingStart += 1
        text: str = self.__currentDialogueSequence.getTextOnPage(self.__currentPageNumber)[0 : self.__visibleCharacters]
        self.__textBox.setText(text)
        self.__visibleCharacters += 1
        if self.__visibleCharacters >= len(self.__currentDialogueSequence.getTextOnPage(self.__currentPageNumber)):
            self.__isTypingCharacters = False

    @property
    def textBox(self) -> text_box.TextBox:
        return self.__textBox