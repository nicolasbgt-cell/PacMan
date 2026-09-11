from dataclasses import dataclass

from pacman.contracts.commands import Command
from pacman.contracts.maze_sources import (
    WALL_NORTH,
    WALL_EAST,
    WALL_SOUTH,
    WALL_WEST,
)
from pacman.engine.player import Player


@dataclass
class GameEngine:
    player: Player
    maze: list[list[int]]

    def handle_command(self, command: Command) -> None:
        if command is Command.MOVE_RIGHT:
            self.player.try_move(self.maze, WALL_EAST)
        elif command is Command.MOVE_LEFT:
            self.player.try_move(self.maze, WALL_WEST)
        elif command is Command.MOVE_UP:
            self.player.try_move(self.maze, WALL_NORTH)
        elif command is Command.MOVE_DOWN:
            self.player.try_move(self.maze, WALL_SOUTH)
