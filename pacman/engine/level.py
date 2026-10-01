from pacman.contracts.snapshots import Position


class Level:
    def __init__(self, maze: list[list[int]]) -> None:
        self.maze = maze
        self.player_start = Position(
            x=len(maze[0]) // 2,
            y=len(maze) // 2,
        )

        last_x = len(maze[0]) - 1
        last_y = len(maze) - 1

        self.super_pacgums = {
            Position(x=0, y=0),
            Position(x=last_x, y=0),
            Position(x=0, y=last_y),
            Position(x=last_x, y=last_y),
        }

        all_positions = {
            Position(x=x, y=y)
            for y, row in enumerate(maze)
            for x, cell in enumerate(row)
            if cell != 15
        }

        self.pacgums = (
            all_positions
            - self.super_pacgums
            - {self.player_start}
        )

        self.ghost_starts = (
            Position(x=0, y=0),
            Position(x=last_x, y=0),
            Position(x=0, y=last_y),
            Position(x=last_x, y=last_y),
        )

    def consume_pacgum(self, position: Position) -> bool:
        if position not in self.pacgums:
            return False

        self.pacgums.remove(position)
        return True

    def consume_super_pacgum(self, position: Position) -> bool:
        if position not in self.super_pacgums:
            return False

        self.super_pacgums.remove(position)
        return True
