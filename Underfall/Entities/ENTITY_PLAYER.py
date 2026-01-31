import pygame

from Underfall import config
from Underfall.Engine.Utility import vector2
from Underfall.Engine.Utility import vector1
from Underfall.Engine import world_entity
from Underfall.Engine import global_events
from Underfall.Engine import global_data

from Underfall.Engine import dialogue_sequence

class Player(world_entity.WorldEntity):
    def __init__(self, world):
        super().__init__(world)
        self.name = "Player"
        self.__animationSprites: dict = {
            "Idle" : [self.getEntitySprite(0, 0, 16, 16)],
            "ForwardWalk" : [self.getEntitySprite(0, 0, 16, 16), self.getEntitySprite(0, 16, 16, 16), self.getEntitySprite(0, 32, 16, 16), self.getEntitySprite(0, 48, 16, 16)]
        }
        self.__currentAnimationIndex: vector1.SpriteAnimationIndex = 0
        self.currentSprite = self.__animationSprites["ForwardWalk"][self.__currentAnimationIndex]

    def everyFrameFunction(self):
        self.__pollMovement()
        self.__pollAttack()

    def __pollMovement(self):
        moveDirection = vector2.Direction(0, 0)
        keysPressedList = pygame.key.get_pressed()
        if keysPressedList[pygame.K_RIGHT]:
            moveDirection.x += 1 # Point right
        if keysPressedList[pygame.K_LEFT]:
            moveDirection.x -= 1 # Point left
        if keysPressedList[pygame.K_DOWN]:
            moveDirection.y += 1 # Point downwards
        if keysPressedList[pygame.K_UP]:
            moveDirection.y -= 1 # Point upwards
        self.moveInDirectionAtSpeed(moveDirection, config.PLAYER_SPEED)
        if not(moveDirection.y == 0) or not(moveDirection.x == 0):
            if self.world.framesElapsed % 10 == 0:
                self.__currentAnimationIndex = (self.__currentAnimationIndex + 1) % 4
                self.__changeToAnimationSprite("ForwardWalk", vector1.SpriteAnimationIndex(self.__currentAnimationIndex))
        else:
            self.__changeToAnimationSprite("Idle", vector1.SpriteAnimationIndex(0))

    def __pollAttack(self):
        justPressedList = pygame.key.get_just_pressed()
        if justPressedList[pygame.K_z] and not global_data.isPerformingDialogueSequence:
            testDialogueSequence = dialogue_sequence.DialogueSequence(["This is an empty dialogue sequence used purely for testing purposes and nothing more. If you feel you ahve ny business with me, piss off =D.", "don skibiid"])
            global_events.performDialogueSequence.fire([testDialogueSequence])

    def __changeToAnimationSprite(self, animationName: str, newAnimationIndex: vector1.SpriteAnimationIndex):
        self.currentSprite = self.__animationSprites[animationName][newAnimationIndex.value]
