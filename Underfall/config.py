# Config.py
#
# Configuration for various core components of the program.

import pygame

from Underfall.Engine.Utility import vector1
from Underfall.Engine.Utility import vector2
from Underfall.LoadingZones import ZONE_TEST

FRAMES_PER_SECOND = 60
STARTING_LOADING_ZONE = ZONE_TEST.TEST_ZONE_2
CAMERA_VIEW_SIZE = vector2.WorldTiles(15, 11)
BACKGROUND_COLOR = pygame.Color(0, 0, 0)
PLAYER_SPEED = vector1.WorldTilesPerSecond(3)
