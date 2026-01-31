# main.py
#
# Call the python interpreter on this file to run the game. If you want to run it via terminal, you
#   must cd into this file's directory, and enter the command:
#   python3 main.py
#   You may replace 'python3' with any other version 3.0+ python interpreters installed on your system.
#
# CONTROLS:
#   Arrow keys to move the player.
#   F1 to toggle fullscreen (only on Windows)
#
# Please don't change anything in this file unless you know what you're doing.
 
import pygame
import sys
import time

pygame.init()
pygame.display.set_mode((100,100))

from Underfall import config
from Underfall.Engine import rendering
from Underfall.Engine import worlds
from Underfall.Engine import windowing
from Underfall.Engine import viewports
from Underfall.Engine import world_camera
from Underfall.Entities import ENTITY_PLAYER
from Underfall.Engine.Utility import vector2
from Underfall.Engine import global_events
from Underfall.Engine import global_data

from Underfall.Engine.UI import dialogue_box
from Underfall.Engine.UI import ui_manager

window = windowing.Window()
window.setLengthAndWidth(vector2.Pixels(500, 500))
window.setTitle("Legend of Underfall")

renderer = rendering.Renderer()

world = worlds.World()
world.loadZone(config.STARTING_LOADING_ZONE)

player = ENTITY_PLAYER.Player(world)
player.setPosition(vector2.WorldTiles(0, 1))
world.addStaticEntity(player)

player2 = ENTITY_PLAYER.Player(world)
player2.setPosition(vector2.WorldTiles(5, 1))
world.addEntity(player2)

rootViewport: viewports.Viewport = window.rootViewport

worldViewport = viewports.Viewport()
worldViewport.setParentViewport(rootViewport)
worldViewport.setTopLeftPosition(vector2.ViewportSizeRatio(0.1, 0))
worldViewport.setSize(vector2.ViewportSizeRatio(0.8, 1))

camera = world_camera.WorldCamera()
camera.setWorld(world)
camera.setEntityToTrack(player)
camera.setViewSize(config.CAMERA_VIEW_SIZE)

uiManager = ui_manager.UIManager()
dialogueBox = dialogue_box.DialogueBox()
uiManager.addUIElement(dialogueBox)
uiManager.addTextBox(dialogueBox.textBox)
worldViewport.addTextboxToViewport(dialogueBox.textBox)

running: bool = True
clock = pygame.time.Clock()
shouldDrawEntityHitBoxes = False
while running:
    startTime = time.perf_counter()
    for event in pygame.event.get():
        match event.type:
            case pygame.QUIT:
                running = False
            case pygame.WINDOWRESIZED:
                window.updateSizeProperties()
                rootViewport.resize()
            case pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    if sys.platform == "win32":
                        window.setFullScreen(not window.isFullscreen)
                if event.key == pygame.K_LSHIFT:
                    shouldDrawEntityHitBoxes = not shouldDrawEntityHitBoxes

    #if world.framesElapsed % 5 == 0:
    #    dialogueBox.incrementVisibleCharacters()
    #    dialogueBox.renderText()

    list(map(lambda entity: entity.everyFrameFunction(), world.currentlyLoadedEntities))

    world.pollCollisionsOnAllEntities()
    uiManager.call_everyFrameFunction_OnAllUIElements()
    #dialogueBox.everyFrameFunction()

    camera.drawVisibleElementsIntoViewport(worldViewport, shouldDrawEntityHitBoxes)
    uiManager.drawUIElementsIntoViewport(worldViewport)
    #worldViewport.blitPygameSurfaceIntoViewport(dialogueBox.pygameSurface, dialogueBox.position, dialogueBox.size, True)

    renderer.addViewportToDrawQueue(rootViewport)
    renderer.draw()
    global_events.pollAllGlobalEvents()
    endTime = time.perf_counter()
    #print(endTime - startTime)
    clock.tick(config.FRAMES_PER_SECOND)
    world.incrementFrameCounter()
    global_data.totalFramesElapsed += 1

print("Frames Elapsed: ", world.framesElapsed)