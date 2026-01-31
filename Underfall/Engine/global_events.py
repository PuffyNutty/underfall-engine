# If you want to create your own events, skip pass the definition of the "GlobalEvent" class.

listOfAllEvents: list = []

class GlobalEvent:
    def __init__(self):
        listOfAllEvents.append(self)
        self.__shouldFireNextFrame = False
        self.__wasJustFired = False
        self.__parametersPassedInWhenFiring: list = []
    
    def fire(self, parameters: list):
        self.__shouldFireNextFrame = True
        self.__parametersPassedInWhenFiring.clear()
        self.__parametersPassedInWhenFiring = parameters

    def poll(self):
        if self.__shouldFireNextFrame:
            self.__wasJustFired = True
            self.__shouldFireNextFrame = False
        else:
            self.__parametersPassedInWhenFiring.clear()
            self.__wasJustFired = False

    @property
    def wasJustFired(self) -> bool:
        return self.__wasJustFired
    
    @property
    def listOfParametersPassedInWhenFiring(self) -> list:
        return self.__parametersPassedInWhenFiring

### ----------------------------------------------------------------------- ###
###                          Add your events here.
### ----------------------------------------------------------------------- ###
performDialogueSequence = GlobalEvent()
### ----------------------------------------------------------------------- ###
###                        End of Events Declaration
### ----------------------------------------------------------------------- ###


def pollAllGlobalEvents():
    list(map(lambda event : event.poll(), listOfAllEvents))