from pacman.contracts.maze_sources import WALL_NORTH, WALL_SOUTH
from pacman.contracts.maze_sources import WALL_EAST, WALL_WEST
from pacman.presentation.theme import Theme
from pacman.presentation.coordinates import resize_picture
import pygame


CORRIDOR: pygame.Surface | None = None
WALL: pygame.Surface | None = None
PATTERN: pygame.Surface | None = None
PLAYER: pygame.Surface | None = None
MENU_BACKGROUND: pygame.Surface | None = None
MENU_SUBTITLE: pygame.Surface | None = None
WALL_THICKNESS_RATIO = 0.12

def load_menu_assets(theme: Theme) -> None:

    global MENU_BACKGROUND, MENU_SUBTITLE

    subtitle = pygame.image.load(theme.choice_of_theme / "menu_subtitle_1024.png")
    background = pygame.image.load(theme.choice_of_theme / "menu_background.png")
    MENU_SUBTITLE = resize_picture(subtitle, (1024, 1024))
    MENU_BACKGROUND = resize_picture(background, (1024, 1024))

def load_tiles(theme: Theme) -> None:

    global CORRIDOR, WALL, PATTERN, PLAYER

    CORRIDOR = pygame.image.load(theme.choice_of_theme / "IMG_3194.JPG")
    WALL = pygame.image.load(theme.choice_of_theme / "IMG_3195.JPG")
    PATTERN = pygame.image.load(theme.choice_of_theme / "IMG_3200.JPG")
    PLAYER = pygame.image.load(theme.choice_of_theme / "nom_fichier.png").convert_alpha()

def draw_maze(
    screen: pygame.Surface,
    maze: list[list[int]],
    cell_size: int,
    offset: tuple[int, int] = (0, 0),
) -> None:
    
    assert CORRIDOR is not None
    assert WALL is not None
    assert PATTERN is not None
    assert PLAYER is not None

    ox, oy = offset

    for y, row in enumerate(maze):
        for x, value in enumerate(row):
            cell_x = (x * cell_size) + ox 
            cell_y = (y * cell_size) + oy

            if value == 15:
                tile = PATTERN
            else:
                tile = CORRIDOR

            resize_tile = resize_picture(tile, (cell_size, cell_size))
            screen.blit(resize_tile, (cell_x, cell_y))

            thickness = int(cell_size * WALL_THICKNESS_RATIO)

            if value & WALL_NORTH:
                resize_wall_north = resize_picture(WALL, (cell_size, thickness))
                screen.blit(resize_wall_north, (cell_x, cell_y))
            if value & WALL_EAST:
                resize_wall_east = resize_picture(WALL, (thickness, cell_size))
                screen.blit(resize_wall_east, (cell_x + cell_size - thickness, cell_y))
            if value & WALL_SOUTH:
                resize_wall_south = resize_picture(WALL, (cell_size, thickness))
                screen.blit(resize_wall_south, (cell_x, cell_y+ cell_size - thickness))
            if value & WALL_WEST:
                resize_wall_west = resize_picture(WALL, (thickness, cell_size))
                screen.blit(resize_wall_west, (cell_x, cell_y))



def draw_player(
    screen: pygame.Surface,
    grid_pos: tuple[int, int],
     cell_size: int,
     offset: tuple[int, int] = (0, 0),
 ) -> None:
 
     assert PLAYER is not None
     ox, oy = offset
     gx, gy = grid_pos

     cell_x = (gx * cell_size) + ox

     resize_player = resize_picture(PLAYER, (cell_size, cell_size))
     screen.blit(resize_player, (cell_x, cell_y))
