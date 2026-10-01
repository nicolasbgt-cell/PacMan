from pacman.contracts.maze_sources import WALL_NORTH, WALL_SOUTH
from pacman.contracts.maze_sources import WALL_EAST, WALL_WEST
from pacman.presentation.theme import Theme
from pacman.presentation.coordinates import resize_picture
from pacman.contracts.snapshots import SessionSnapshot, Position
from collections.abc import Sequence
import pygame


CORRIDOR: pygame.Surface | None = None
WALL: pygame.Surface | None = None
PATTERN: pygame.Surface | None = None
PLAYER: pygame.Surface | None = None
MENU_BACKGROUND: pygame.Surface | None = None
PACGUM: pygame.Surface | None = None
SUPER_PACGUM: pygame.Surface | None = None
GHOST: dict[str, pygame.Surface] = {}
FRONT_TITLE: pygame.font.Font
FRONT_SUBTITLE: pygame.font.Font
FRONT_MENU: pygame.font.Font
FRONT_MENU_HIGH_SCORE: pygame.font.Font
FRONT_MENU_SELECTED: pygame.font.Font
FRONT_MENU_INSTRUC: pygame.font.Font
FRONT_MENU_INSTRUC_: pygame.font.Font
FRONT_PAUSE: pygame.font.Font
FRONT_HUD: pygame.font.Font | None = None
WALL_THICKNESS_RATIO = 0.07


def load_start_assets(theme: Theme) -> None:

    """Load the background used by the splash screen and menus."""

    global MENU_BACKGROUND

    background = pygame.image.load(theme.choice_of_theme /
                                   "background.JPG")
    MENU_BACKGROUND = resize_picture(background, (896, 896))


def load_menu_assets(theme: Theme) -> None:

    """Load the fonts used by the menu screens."""

    global FRONT_TITLE, FRONT_SUBTITLE, FRONT_MENU, FRONT_MENU_SELECTED
    global FRONT_MENU_INSTRUC, FRONT_MENU_INSTRUC_
    global FRONT_PAUSE, FRONT_MENU_HIGH_SCORE

    FRONT_TITLE = pygame.font.Font(theme.choice_of_theme / "Silkscreen" /
                                   "Silkscreen-Regular.ttf", 100)
    FRONT_SUBTITLE = pygame.font.Font(theme.choice_of_theme / "Silkscreen" /
                                      "Silkscreen-Regular.ttf", 30)
    FRONT_MENU = pygame.font.Font(theme.choice_of_theme / "Silkscreen" /
                                  "Silkscreen-Bold.ttf", 42)
    FRONT_MENU_SELECTED = pygame.font.Font(theme.choice_of_theme /
                                           "Silkscreen" /
                                           "Silkscreen-Bold.ttf", 42)
    FRONT_MENU_HIGH_SCORE = pygame.font.Font(theme.choice_of_theme /
                                             "Silkscreen" /
                                             "Silkscreen-Regular.ttf", 35)
    FRONT_MENU_INSTRUC = pygame.font.Font(theme.choice_of_theme /
                                          "Silkscreen" /
                                          "Silkscreen-Regular.ttf", 42)
    FRONT_MENU_INSTRUC_ = pygame.font.Font(theme.choice_of_theme /
                                           "Silkscreen" /
                                           "Silkscreen-Regular.ttf", 22)
    FRONT_PAUSE = pygame.font.Font(theme.choice_of_theme /
                                   "Silkscreen" /
                                   "Silkscreen-Bold.ttf", 70)


def load_play_assets(theme: Theme) -> None:

    """Load the images and fonts used during a game."""

    global CORRIDOR, WALL, PATTERN, PLAYER, PACGUM, GHOST, SUPER_PACGUM
    global FRONT_HUD

    CORRIDOR = pygame.image.load(theme.choice_of_theme / "corridor.png")
    WALL = pygame.image.load(theme.choice_of_theme / "wall.png")
    PATTERN = pygame.image.load(theme.choice_of_theme / "pattern.png")
    PLAYER = pygame.image.load(theme.choice_of_theme /
                               "player.png").convert_alpha()
    PACGUM = pygame.image.load(theme.choice_of_theme /
                               "pacgum.png").convert_alpha()
    SUPER_PACGUM = pygame.image.load(theme.choice_of_theme /
                                     "superpacgum.png")
    GHOST = {"blue": pygame.image.load(theme.choice_of_theme /
                                       "ghost_blue.png").convert_alpha(),
             "red": pygame.image.load(theme.choice_of_theme /
                                      "ghost_red.png").convert_alpha(),
             "orange": pygame.image.load(theme.choice_of_theme /
                                         "ghost_orange.png").convert_alpha(),
             "pink": pygame.image.load(theme.choice_of_theme /
                                       "ghost_pink.png").convert_alpha(),
             "frightened": pygame.image.load(theme.choice_of_theme /
                                             "frightened.png").convert_alpha()}
    FRONT_HUD = pygame.font.Font(theme.choice_of_theme /
                                 "Silkscreen" /
                                 "Silkscreen-Bold.ttf", 20)


def draw_maze(
    screen: pygame.Surface,
    maze: Sequence[Sequence[int]],
    cell_size: int,
    offset: tuple[int, int] = (0, 0),
) -> None:

    """Draw the maze walls on the screen."""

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
                resize_wall_north = resize_picture(WALL,
                                                   (cell_size, thickness))
                screen.blit(resize_wall_north, (cell_x, cell_y))
            if value & WALL_EAST:
                resize_wall_east = resize_picture(WALL,
                                                  (thickness, cell_size))
                screen.blit(resize_wall_east,
                            (cell_x + cell_size - thickness, cell_y))
            if value & WALL_SOUTH:
                resize_wall_south = resize_picture(WALL,
                                                   (cell_size, thickness))
                screen.blit(resize_wall_south,
                            (cell_x, cell_y + cell_size - thickness))
            if value & WALL_WEST:
                resize_wall_west = resize_picture(WALL,
                                                  (thickness, cell_size))
                screen.blit(resize_wall_west, (cell_x, cell_y))


def draw_player(
    screen: pygame.Surface,
    cell_x: float,
    cell_y: float,
    cell_size: int,
 ) -> None:

    """Draw the player at the given pixel position."""

    assert PLAYER is not None

    margin = int(cell_size * 0.15)
    size = cell_size - 2 * margin
    resize_player = resize_picture(PLAYER, (size, size))
    screen.blit(resize_player, (cell_x + margin, cell_y + margin))


def draw_pacgums(
        screen: pygame.Surface,
        grid_pos: Position,
        cell_size: int,
        offset: tuple[int, int] = (0, 0),
) -> None:

    """Draw a pacgum at the given grid position."""

    assert PACGUM is not None
    ox, oy = offset
    gx, gy = grid_pos.x, grid_pos.y

    cell_x = (gx * cell_size) + ox
    cell_y = (gy * cell_size) + oy

    margin = int(cell_size * 0.31)
    size = cell_size - 2 * margin
    resize_player = resize_picture(PACGUM, (size, size))
    screen.blit(resize_player, (cell_x + margin, cell_y + margin))


def draw_super_pacgums(
        screen: pygame.Surface,
        grid_pos: Position,
        cell_size: int,
        offset: tuple[int, int] = (0, 0),
) -> None:

    """Draw a super-pacgum at the given grid position."""

    assert SUPER_PACGUM is not None
    ox, oy = offset
    gx, gy = grid_pos.x, grid_pos.y

    cell_x = (gx * cell_size) + ox
    cell_y = (gy * cell_size) + oy

    margin = int(cell_size * 0.31)
    size = cell_size - 2 * margin
    resize_superpacgum = resize_picture(SUPER_PACGUM, (size, size))
    screen.blit(resize_superpacgum, (cell_x + margin, cell_y + margin))


def draw_ghost(
        screen: pygame.Surface,
        cell_x: float,
        cell_y: float,
        cell_size: int,
        color: str,
) -> None:

    """Draw a ghost of the given color at a pixel position."""

    assert color in GHOST

    margin = int(cell_size * 0.15)
    size = cell_size - 2 * margin
    resize_ghost = resize_picture(GHOST[color], (size, size))
    screen.blit(resize_ghost, (cell_x + margin, cell_y + margin))


def draw_hud(
        screen: pygame.Surface,
        session: SessionSnapshot,
        hud_height: int,
) -> None:

    """Draw lives, score, level and remaining time below the maze."""

    assert FRONT_HUD is not None

    live = FRONT_HUD.render(f"LIVE: {session.lives}", True, (255, 255, 0))
    score = FRONT_HUD.render(f"SCORE: {session.score}", True, (255, 255, 0))
    level = FRONT_HUD.render(f"LEVEL: {session.level}", True, (255, 255, 0))
    time_text = FRONT_HUD.render(f"TIME: {session.remaining_time:.0f}",
                                 True, (255, 255, 0))

    window_width = screen.get_width()
    window_height = screen.get_height()
    hud_center_y = window_height - hud_height // 2

    pos_live = live.get_rect(center=(window_width * 1 // 8, hud_center_y))
    pos_score = score.get_rect(center=(window_width * 3 // 8, hud_center_y))
    pos_level = level.get_rect(center=(window_width * 5 // 8, hud_center_y))
    pos_time = time_text.get_rect(center=(window_width * 7 // 8, hud_center_y))

    screen.blit(live, pos_live)
    screen.blit(score, pos_score)
    screen.blit(level, pos_level)
    screen.blit(time_text, pos_time)
