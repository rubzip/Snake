from enum import Enum
from .position import Position


class Direction(Enum):
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3

    def __snake_rotation(self, desired: "Direction") -> "Direction":
        if (self.value % 2) != (desired.value % 2):
            return desired
        return self

    def up(self) -> "Direction":
        return self.__snake_rotation(Direction.UP)

    def down(self) -> "Direction":
        return self.__snake_rotation(Direction.DOWN)

    def left(self) -> "Direction":
        return self.__snake_rotation(Direction.LEFT)

    def right(self) -> "Direction":
        return self.__snake_rotation(Direction.RIGHT)


class Snake:
    def __init__(self, head: tuple[int, int], direction: Direction = Direction.UP, body: list[tuple[int, int]] | None = None, apple_buffer: int = 0):
        self.head = Position(*head)
        self.body = [] if body is None else [Position(x, y) for (x, y) in body]  # FIFO
        self.direction = direction
        self.apple_buffer = apple_buffer

    ## Movement
    def step(self) -> None:
        prev_head = self.head.copy()
        self.__move_forward()
        self.body.append(prev_head)

        if self.apple_buffer <= 0:
            self.body.pop(0)
        else:
            self.apple_buffer -= 1

    def up(self):
        self.direction = self.direction.up()
    
    def left(self):
        self.direction = self.direction.left()

    def down(self):
        self.direction = self.direction.down()
    
    def right(self):
        self.direction = self.direction.right()

    def __move_forward(self) -> None:
        if self.direction == Direction.UP:
            self.head = self.head.move_up()
        elif self.direction == Direction.LEFT:
            self.head = self.head.move_left()
        elif self.direction == Direction.DOWN:
            self.head = self.head.move_down()
        elif self.direction == Direction.RIGHT:
            self.head = self.head.move_right()
    
    ## Colision
    def check_autocollision(self) -> bool:
        return any(self.head.check_collision(pos) for pos in self.body)
    
    def check_wall_collision(self, height: int, width: int) -> bool:
        return self.head.check_wall_collision(height, width)
    
    def check_collision(self, object: Position) -> bool:
        return self.head.check_collision(object)

    ## Object interaction
    def eat_apple(self) -> None:
        self.apple_buffer += 1

    def eat_poisoned_apple(self) -> None:
        if self.body:
            self.body.pop(0)

    ## Representation
    def get_pixels(self) -> list[tuple[int, int]]:
        return [(p.x, p.y) for p in (self.head, *self.body)]
