from enum import Enum
import random
from .snake import Snake
from .position import Position


class Board:
    def __init__(self, height: int, width: int, snake: Snake):
        self.HEIGHT = height
        self.WIDTH = width
        
        self.apple = None
        self.poisoned_apple = None

        self.add_apple(snake)
        self.add_poisoned_apple(snake)
    
    def interact_with_snake(self, snake: Snake):
        if snake.check_collision(self.apple):
            snake.eat_apple()
            self.add_apple(snake)
        if snake.check_collision(self.poisoned_apple):
            snake.eat_poisoned_apple()
            self.add_poisoned_apple(snake)
    
    def check_wall_collision(self, snake: Snake) -> bool:
        return snake.check_wall_collision(self.HEIGHT, self.WIDTH)

    def get_status(self):
        apple = (self.apple.x, self.apple.y) if self.apple else None
        poisoned = (self.poisoned_apple.x, self.poisoned_apple.y) if self.poisoned_apple else None
        return apple, poisoned
    
    def add_apple(self, snake: Snake):
        self.apple = self._get_free_pos(snake)

    def add_poisoned_apple(self, snake: Snake):
        self.poisoned_apple = self._get_free_pos(snake)

    def _get_free_pos(self, snake: Snake) -> Position | None:
        free_spaces = self._get_free_spaces(snake)
        return random.choice(free_spaces) if free_spaces else None

    def _get_free_spaces(self, snake: Snake) -> list[Position]:
        occupied = [snake.head] + snake.body
        if self.apple:
            occupied.append(self.apple)
        if self.poisoned_apple:
            occupied.append(self.poisoned_apple)

        free = []
        for y in range(self.HEIGHT):
            for x in range(self.WIDTH):
                pos = Position(x, y)
                if pos not in occupied:
                    free.append(pos)
        return free
