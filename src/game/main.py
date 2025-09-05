import sys
import pygame
from src.game.settings import *
from src.game.controller import Controller
from src.logic.snake_game import SnakeGame


class SnakeApp:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (BOARD_WIDTH * CELL_SIZE, BOARD_HEIGHT * CELL_SIZE)
        )
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 48)

        self.game = SnakeGame(width=BOARD_WIDTH, height=BOARD_HEIGHT)
        self.controller = Controller(controls=Controls)
        self.running = True
        self.last_move_time = pygame.time.get_ticks()

    def draw_board(self):
        apples, poisoned, snake_pixels = self.game.get_game_status()

        self.fill_board()
        self.draw_apple(apples)
        self.draw_poisoned(poisoned)
        self.draw_snake(snake_pixels)

        pygame.display.flip()

    def __draw_square(self, pos: tuple[int, int], color: tuple[int, int, int]):
        ax, ay = pos
        pygame.draw.rect(
            self.screen, color, (ax * CELL_SIZE, ay * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

    def fill_board(self):
        self.screen.fill(COLORS.BACKGROUND)

    def draw_apple(self, apple):
        self.__draw_square(apple, COLORS.APPLE)

    def draw_poisoned(self, poisoned):
        self.__draw_square(poisoned, COLORS.POISON)

    def draw_snake(self, snake: list[tuple[int, int]]):
        for pos in snake:
            self.__draw_square(pos, COLORS.SNAKE)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        self.controller.handle_event(self.game)

    def show_game_over(self):
        self.fill_board()
        text = self.font.render("GAME OVER", True, COLORS.WHITE)
        text_rect = text.get_rect(
            center=(BOARD_WIDTH * CELL_SIZE // 2, BOARD_HEIGHT * CELL_SIZE // 2)
        )
        self.screen.blit(text, text_rect)
        pygame.display.flip()
        pygame.time.wait(2000)

    def run(self):
        while self.running:
            self.handle_events()

            # Mueve la serpiente solo si ha pasado MOVE_DELAY ms
            now = pygame.time.get_ticks()
            if now - self.last_move_time >= MOVE_DELAY:
                game_over = self.game.step()
                self.last_move_time = now

                if game_over:
                    self.show_game_over()
                    self.game.restart()

            self.draw_board()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = SnakeApp()
    app.run()
