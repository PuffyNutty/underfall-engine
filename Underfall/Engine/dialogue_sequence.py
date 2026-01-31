from Underfall.Engine.Utility import vector1

class DialogueSequence:
    def __init__(self, text: list[str]):
        self.__typingSpeed = vector1.CharactersPerSecond(60)
        self.__textOnPages: list[str] = text

    def getTextOnPage(self, pageNumber) -> str:
        return self.__textOnPages[pageNumber]
    
    @property
    def typingSpeed(self):
        return self.__typingSpeed
    
    @property
    def numberOfPages(self):
        return len(self.__textOnPages)