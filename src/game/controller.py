import pygame
from src.logic.snake_game import SnakeGame
from .settings import Controls


class Controller:
    def __init__(self, controls: Controls):
        self.controls = controls
        self.key_order = [
            controls.QUIT,
            controls.MOVE_LEFT,
            controls.MOVE_RIGHT,
            controls.MOVE_DOWN,
            controls.MOVE_UP,
        ]

    def _listen_keys(self):
        keys = pygame.key.get_pressed()
        for action in self.key_order:
            if action.value is not None and keys[action.value]:
                return action
        return None

    def handle_event(self, game: SnakeGame):
        action = self._listen_keys()
        if action:
            if action == self.controls.QUIT:
                pygame.quit()
                exit()
            elif action == self.controls.MOVE_LEFT:
                game.move_left()
            elif action == self.controls.MOVE_RIGHT:
                game.move_right()
            elif action == self.controls.MOVE_DOWN:
                game.move_down()
            elif action == self.controls.MOVE_UP:
                game.move_up()
