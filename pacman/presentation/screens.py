from pacman.presentation import renderer
from pacman.contracts.snapshots import EngineSnapshot, SessionSnapshot
from pacman.contracts.snapshots import GhostState
import pygame


def _require_surface(
    surface: pygame.Surface | None,
    asset_name: str,
) -> pygame.Surface:
    """Return a loaded image or report an invalid rendering state."""
    if surface is None:
        raise RuntimeError(f"{asset_name} must be loaded before drawing")
    return surface


def draw_title(screen: pygame.Surface) -> None:

    """Draw the title of the splash screen."""

    center_x = screen.get_width() // 2
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")
    screen.blit(background, (0, 0))
    elapsed = pygame.time.get_ticks()

    title = renderer.FRONT_TITLE.render(
        "PACMAN", True, (255, 255, 0))
    subtitle = renderer.FRONT_SUBTITLE.render(
        "Push SPACE to play", True, (255, 255, 0))

    center_of_title = title.get_rect(center=(center_x, 400))
    center_of_sub = subtitle.get_rect(center=(center_x, 520))

    if elapsed > 1500:

        screen.blit(title, center_of_title)

        if elapsed > 2500:

            screen.blit(subtitle, center_of_sub)


def draw_menu(screen: pygame.Surface, selected: int) -> None:

    """Draw the main menu and highlight the selected entry."""

    center_x = screen.get_width() // 2
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")
    play = renderer.FRONT_MENU.render(
        "---- PLAY ----", True, (255, 255, 0))
    high_score = renderer.FRONT_MENU.render(
        "- HIGH SCORE -", True, (255, 255, 0))
    instruction = renderer.FRONT_MENU.render(
        "- INSTRUCTION -", True, (255, 255, 0))
    exit = renderer.FRONT_MENU.render(
        "-- EXIT --", True, (255, 255, 0))

    center_play = play.get_rect(center=(center_x, 250))
    center_high_score = high_score.get_rect(center=(center_x, 375))
    center_inst = instruction.get_rect(center=(center_x, 525))
    center_exit = exit.get_rect(center=(center_x, 650))

    screen.blit(background, (0, 0))
    screen.blit(play, center_play)
    screen.blit(high_score, center_high_score)
    screen.blit(instruction, center_inst)
    screen.blit(exit, center_exit)

    if selected == 0:

        play = renderer.FRONT_MENU_SELECTED.render(
            "---- PLAY ----", True, (255, 160, 0))
        screen.blit(play, center_play)

    elif selected == 1:

        high_score = renderer.FRONT_MENU_SELECTED.render(
            "- HIGH SCORE -", True, (255, 160, 0))
        screen.blit(high_score, center_high_score)

    elif selected == 2:

        instruction = renderer.FRONT_MENU_SELECTED.render(
            "- INSTRUCTION -", True, (255, 160, 0))
        screen.blit(instruction, center_inst)

    elif selected == 3:

        exit = renderer.FRONT_MENU_SELECTED.render(
            "-- EXIT --", True, (255, 160, 0))
        screen.blit(exit, center_exit)


def draw_highscores(screen: pygame.Surface, highscore: tuple) -> None:

    """Draw the table of the best scores."""

    center_x = screen.get_width() // 2
    elapsed_sco = pygame.time.get_ticks()
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")

    score_text = renderer.FRONT_MENU.render(
        "HIGH SCORE", True, (255, 255, 0))
    exit_text = renderer.FRONT_MENU_INSTRUC.render(
        "MENU", True, (255, 255, 0))

    position = score_text.get_rect(center=(center_x, 112))
    exit_pos = exit_text.get_rect(center=(center_x, 722))

    screen.blit(background, (0, 0))
    screen.blit(score_text, position)

    for index, entry in enumerate(highscore):

        line_text = renderer.FRONT_MENU_HIGH_SCORE.render(
                f"{index + 1}. {entry.name} - {entry.score}",
                True, (255, 255, 0))
        line_position = line_text.get_rect(center=(380, 250 + index * 40))
        screen.blit(line_text, line_position)

    if elapsed_sco > 1700:

        if (elapsed_sco // 1000) % 2 == 0:

            screen.blit(exit_text, exit_pos)


def draw_instruction(screen: pygame.Surface) -> None:

    """Draw the table of the best scores."""

    center_x = screen.get_width() // 2
    elapsed_inst = pygame.time.get_ticks()
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")

    title = renderer.FRONT_MENU_INSTRUC.render(
        "GAME INSTRUCTION", True, (255, 255, 0))
    up = renderer.FRONT_MENU_INSTRUC_.render(
        "w or ^ - UP", True, (255, 255, 0))
    down = renderer.FRONT_MENU_INSTRUC_.render(
        "s or v - DOWN", True, (255, 255, 0))
    right = renderer.FRONT_MENU_INSTRUC_.render(
        "d or -> - RIGHT", True, (255, 255, 0))
    left = renderer.FRONT_MENU_INSTRUC_.render(
        "a or <- - LEFT", True, (255, 255, 0))
    dot = renderer.FRONT_MENU_INSTRUC_.render(
        "DOTS - +10 PTS", True, (255, 255, 0))
    power_dot = renderer.FRONT_MENU_INSTRUC_.render(
        "POWER DOTS - GHOSTS TURN BLUE", True, (255, 255, 0))
    blue_ghost = renderer.FRONT_MENU_INSTRUC_.render(
        "BLUE GHOST - EAT IT! +200 PTS", True, (255, 255, 0))
    normal_ghost = renderer.FRONT_MENU_INSTRUC_.render(
        "NORMAL GHOST - AVOID! -1 LIFE", True, (255, 255, 0))
    exit_menu = renderer.FRONT_MENU_INSTRUC.render(
        "MENU", True, (255, 255, 0))

    pos_title = title.get_rect(center=(center_x, 90))
    pos_up = up.get_rect(center=(center_x, 500))
    pos_down = down.get_rect(center=(center_x, 550))
    pos_right = right.get_rect(center=(center_x, 600))
    pos_left = left.get_rect(center=(center_x, 650))
    pos_dot = dot.get_rect(center=(center_x, 200))
    pos_power_dot = power_dot.get_rect(center=(center_x, 250))
    pos_blue_ghost = blue_ghost.get_rect(center=(center_x, 300))
    pos_normal_ghost = normal_ghost.get_rect(center=(center_x, 350))
    pos_exit = exit_menu.get_rect(center=(center_x, 750))

    screen.blit(background, (0, 0))
    screen.blit(title, pos_title)
    screen.blit(up, pos_up)
    screen.blit(down, pos_down)
    screen.blit(right, pos_right)
    screen.blit(left, pos_left)
    screen.blit(dot, pos_dot)
    screen.blit(power_dot, pos_power_dot)
    screen.blit(blue_ghost, pos_blue_ghost)
    screen.blit(normal_ghost, pos_normal_ghost)

    if elapsed_inst > 1700:

        if (elapsed_inst // 1000) % 2 == 0:

            screen.blit(exit_menu, pos_exit)


def draw_play(
          screen: pygame.Surface,
          engine: EngineSnapshot,
          session: SessionSnapshot,
          displayed_player_x: float,
          displayed_player_y: float,
          displayed_ghosts: dict[int, list[float]],
          HUD_HEIGHT: int,
          cell_size: int,
          offset: tuple[int, int]) -> None:

    """Draw the maze, the player, the ghosts and the HUD."""

    corridor = _require_surface(renderer.CORRIDOR, "corridor")
    screen.blit(corridor, (0, 0))

    renderer.draw_maze(screen, engine.maze.maze, cell_size, offset)
    renderer.draw_player(screen, displayed_player_x,
                         displayed_player_y, cell_size)
    renderer.draw_hud(screen, session, HUD_HEIGHT)

    for pos in engine.pacgums:

        renderer.draw_pacgums(screen, pos, cell_size, offset)

    for pos in engine.super_pacgums:

        renderer.draw_super_pacgums(screen, pos, cell_size, offset)

    for i, ghost in enumerate(engine.ghosts):

        ghost_x, ghost_y = displayed_ghosts[i]

        if ghost.state is GhostState.NORMAL:

            renderer.draw_ghost(screen, ghost_x, ghost_y, cell_size,
                                ghost.color)

        elif ghost.state is GhostState.EATEN:

            pass

        elif ghost.state is GhostState.FRIGHTENED:

            renderer.draw_ghost(screen, ghost_x, ghost_y, cell_size,
                                "frightened")


def draw_game_over(screen: pygame.Surface) -> None:

    """Draw the game-over screen."""

    center_x = screen.get_width() // 2
    elapsed_inst = pygame.time.get_ticks()
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")
    screen.blit(background, (0, 0))

    game_over = renderer.FRONT_MENU_INSTRUC.render(
        "GAME OVER", True, (255, 255, 0))
    push_space = renderer.FRONT_MENU_INSTRUC.render(
        "Push space", True, (255, 255, 0))

    center_go = game_over.get_rect(center=(center_x, 350))
    center_ps = push_space.get_rect(center=(center_x, 520))

    screen.blit(game_over, center_go)

    if elapsed_inst > 1500:

        if (elapsed_inst // 1000) % 2 == 0:

            screen.blit(push_space, center_ps)


def draw_player_name(screen: pygame.Surface,
                     player_name: str,
                     score: int) -> None:

    """Draw the name entry screen with the final score."""

    elapsed_inst = pygame.time.get_ticks()
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")

    screen.blit(background, (0, 0))

    if (elapsed_inst // 500) % 2 == 0:
        cursor = "_"
    else:
        cursor = " "

    title = renderer.FRONT_MENU_INSTRUC.render(
        "ENTER YOUR NAME", True, (255, 255, 0))
    score_player = renderer.FRONT_MENU_INSTRUC.render(
        f"Your score: {score}", True, (255, 255, 0))
    name = renderer.FRONT_MENU_INSTRUC.render(
        f"{player_name}{cursor}", True, (255, 255, 0))

    center_x = screen.get_width() // 2
    center_title = title.get_rect(center=(center_x, 300))
    center_score = score_player.get_rect(center=(center_x, 420))
    center_name = name.get_rect(center=(center_x, 540))

    screen.blit(title, center_title)
    screen.blit(score_player, center_score)
    screen.blit(name, center_name)


def draw_victory(screen: pygame.Surface) -> None:

    """Draw the victory screen."""

    center_x = screen.get_width() // 2
    elapsed_inst = pygame.time.get_ticks()
    background = _require_surface(renderer.MENU_BACKGROUND, "menu background")
    screen.blit(background, (0, 0))

    victory = renderer.FRONT_MENU_INSTRUC.render(
        "VICTORY", True, (255, 255, 0))
    push_space = renderer.FRONT_MENU_INSTRUC.render(
        "Push space", True, (255, 255, 0))

    center_vi = victory.get_rect(center=(center_x, 350))
    center_ps = push_space.get_rect(center=(center_x, 520))

    screen.blit(victory, center_vi)

    if (elapsed_inst // 1000) % 2 == 0:

        screen.blit(push_space, center_ps)


def draw_pause(screen: pygame.Surface) -> None:

    """Draw the pause menu over the frozen game."""

    center_x = screen.get_width() // 2
    elapsed_inst = pygame.time.get_ticks()
    overlay = pygame.Surface(screen.get_size())
    overlay.set_alpha(150)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    pause = renderer.FRONT_PAUSE.render(
        "PAUSE", True, (255, 255, 0))
    resume = renderer.FRONT_MENU_INSTRUC.render(
        "Space to resume", True, (255, 255, 0))

    center_pa = pause.get_rect(center=(center_x, 400))
    center_res = resume.get_rect(center=(center_x, 520))

    screen.blit(pause, center_pa)

    if (elapsed_inst // 1000) % 2 == 0:

        screen.blit(resume, center_res)
