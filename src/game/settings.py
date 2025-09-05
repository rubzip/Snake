from enum import Enum
from dataclasses import dataclass
import pygame

BOARD_WIDTH = 40
BOARD_HEIGHT = 40

CELL_SIZE = 10

FPS = 60
MOVE_DELAY = 200


class Controls(Enum):
    MOVE_LEFT = pygame.K_LEFT
    MOVE_RIGHT = pygame.K_RIGHT
    MOVE_DOWN = pygame.K_DOWN
    MOVE_UP = pygame.K_UP
    QUIT = pygame.K_q
    NONE = None


@dataclass(frozen=True)
class COLORS:
    BACKGROUND = (0, 0, 0)
    WHITE = (255, 255, 255)
    SNAKE = (0, 255, 0)
    APPLE = (255, 0, 0)
    POISON = (160, 32, 240)
