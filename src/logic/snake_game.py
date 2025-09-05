from .snake import Snake
from .board import Board


class SnakeGame:
    def __init__(self, width, height, init_pos=None):
        self.width = width
        self.height = height
        self.init_pos = (width // 2, height // 2) if init_pos is None else init_pos

        self.restart()

    def restart(self):
        self.snake = Snake(head=self.init_pos, apple_buffer=3)
        self.board = Board(height=self.height, width=self.width, snake=self.snake)
        self.is_game_over = False
    
    def move_up(self):
        self.snake.up()
    
    def move_left(self):
        self.snake.left()

    def move_right(self):
        self.snake.right()
    
    def move_down(self):
        self.snake.down()
    
    def step(self) -> bool:
        self.snake.step()
        self.board.interact_with_snake(self.snake)

        self.is_game_over = (
            self.board.check_wall_collision(self.snake)
            or self.snake.check_autocollision()
        )
        return self.is_game_over
    
    def get_game_status(self):
        apple, poisoned = self.board.get_status()
        snake_pixels = self.snake.get_pixels()
        return apple, poisoned, snake_pixels
