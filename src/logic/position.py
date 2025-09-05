from dataclasses import dataclass

@dataclass
class Position:
    x: int
    y: int

    ## Movement
    def __move(self, dx: int, dy: int) -> "Position":
        return Position(self.x + dx, self.y + dy)

    def move_up(self) -> "Position":
        return self.__move(0, -1)

    def move_down(self) -> "Position":
        return self.__move(0, 1)

    def move_left(self) -> "Position":
        return self.__move(-1, 0)

    def move_right(self) -> "Position":
        return self.__move(1, 0)
    
    ## Collision
    def check_collision(self, pos: "Position") -> bool:
        return self == pos

    def check_wall_collision(self, height: int, width: int) -> bool:
        return not (0 <= self.x < width and 0 <= self.y < height)

    ## Copy
    def copy(self) -> "Position":
        return Position(self.x, self.y)
