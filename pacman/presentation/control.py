from pacman.presentation.theme import Theme
from pacman.presentation import renderer
from pacman.contracts.commands import Command
from pacman.application.bootstrap import build_application
from pacman.config.config_loader import load_config
from pacman.contracts.snapshots import Screen
from pacman.presentation import screens
from pacman.services.cheat_service import CheatCommand
import pygame


KEY_COMMAND = {
    pygame.K_w: Command.MOVE_UP,
    pygame.K_UP: Command.MOVE_UP,
    pygame.K_d: Command.MOVE_RIGHT,
    pygame.K_RIGHT: Command.MOVE_RIGHT,
    pygame.K_s: Command.MOVE_DOWN,
    pygame.K_DOWN: Command.MOVE_DOWN,
    pygame.K_a: Command.MOVE_LEFT,
    pygame.K_LEFT: Command.MOVE_LEFT,
    pygame.K_SPACE: Command.PAUSE,
    pygame.K_RETURN: Command.CONFIRM,
    pygame.K_KP_ENTER: Command.CONFIRM,
    pygame.K_ESCAPE: Command.BACK,
    pygame.K_q: Command.QUIT
}

KEY_CHEAT = {
    pygame.K_F1: CheatCommand.TOGGLE_INVINCIBILITY,
    pygame.K_F2: CheatCommand.TOGGLE_GHOST_FREEZE,
    pygame.K_F3: CheatCommand.EXTRA_LIFE,
    pygame.K_F4: CheatCommand.SKIP_LEVEL
}

MENU_SIZE = (896, 896)
HUD_HEIGHT = 70


def run(config_path: str) -> None:

    """Run the game window until the player quits."""

    config = load_config(config_path)
    app = build_application(config)

    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode(MENU_SIZE)
    running = True

    courrent_theme = Theme.THEME_RED
    courrent_screen = Screen.MENU
    highscore: tuple = ()
    on_splash = True
    selected = 0
    menu = ["play", "high_score", "instruction", "exit"]

    player_name = ""
    renderer.load_start_assets(courrent_theme)
    renderer.load_menu_assets(courrent_theme)

    displayed_player_x = 0.0
    displayed_player_y = 0.0
    speed = 0.2
    displayed_ghosts: dict[int, list[float]] = {}

    while running:

        session = app.session_snapshot()
        engine = app.engine_snapshot()
        courrent_screen = session.screen

        play_area_width = MENU_SIZE[0]
        play_area_height = MENU_SIZE[1] - HUD_HEIGHT

        cell_size = min(play_area_width // engine.maze.width,
                        play_area_height // engine.maze.height)

        play_window_size = (
            cell_size * engine.maze.width,
            cell_size * engine.maze.height + HUD_HEIGHT,
        )
        if courrent_screen in (Screen.PLAY, Screen.PAUSE):
            window_size = play_window_size
        else:
            window_size = MENU_SIZE

        if window_size != screen.get_size():
            screen = pygame.display.set_mode(window_size)

        offset = (0, 0)

        target_player_x = engine.player.grid_pos.x * cell_size + offset[0]
        target_player_y = engine.player.grid_pos.y * cell_size + offset[1]

        displayed_player_x += (target_player_x - displayed_player_x) * speed
        displayed_player_y += (target_player_y - displayed_player_y) * speed

        for i, ghost in enumerate(engine.ghosts):

            target_x = ghost.grid_pos.x * cell_size + offset[0]
            target_y = ghost.grid_pos.y * cell_size + offset[1]

            if i not in displayed_ghosts:
                displayed_ghosts[i] = [float(target_x), float(target_y)]

            displayed_ghosts[i][0] += (target_x -
                                       displayed_ghosts[i][0]) * speed
            displayed_ghosts[i][1] += (target_y -
                                       displayed_ghosts[i][1]) * speed

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                command = KEY_COMMAND.get(event.key)
                cheat_command = KEY_CHEAT.get(event.key)

                if (cheat_command is not None
                        and courrent_screen == Screen.PLAY):

                    app.handle_cheat(cheat_command)

                if (command is not None and courrent_screen in
                        (Screen.PLAY, Screen.PAUSE)):

                    app.handle_command(command)

                if (event.key == pygame.K_t
                        and courrent_screen != Screen.PLAYER_NAME):

                    if courrent_theme == Theme.THEME_RED:
                        courrent_theme = Theme.THEME_BLUE
                    else:
                        courrent_theme = Theme.THEME_RED

                    renderer.load_start_assets(courrent_theme)
                    renderer.load_menu_assets(courrent_theme)
                    renderer.load_play_assets(courrent_theme)

                if event.key == pygame.K_SPACE and on_splash:

                    renderer.load_menu_assets(courrent_theme)
                    on_splash = False

                if courrent_screen == Screen.MENU and not on_splash:

                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        selected = (selected - 1) % len(menu)

                    if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        selected = (selected + 1) % len(menu)

                    if selected == 0:

                        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                            renderer.load_play_assets(courrent_theme)
                            app.handle_command(Command.CONFIRM)

                    elif selected == 1:

                        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                            highscore = app.highscores()
                            app.show_highscores()

                    elif selected == 2:

                        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                            app.show_instructions()

                    elif selected == 3:

                        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                            running = False

                elif courrent_screen == Screen.HIGHSCORES:

                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER,
                                     pygame.K_SPACE, pygame.K_ESCAPE):

                        app.handle_command(Command.BACK)

                elif courrent_screen == Screen.INSTRUCTIONS:

                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER,
                                     pygame.K_SPACE, pygame.K_ESCAPE):

                        app.handle_command(Command.BACK)

                elif courrent_screen in (Screen.GAME_OVER,
                                         Screen.VICTORY):

                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER,
                                     pygame.K_SPACE):

                        app.handle_command(Command.CONFIRM)

                elif courrent_screen == Screen.PLAYER_NAME:

                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                        try:
                            app.submit_player_name(player_name or "AAA")
                            player_name = ""

                        except ValueError:
                            pass

                    elif event.key == pygame.K_BACKSPACE:

                        player_name = player_name[:-1]

                    elif (event.unicode != ""
                          and event.unicode.isprintable()
                          and len(player_name) < 10):

                        player_name += event.unicode

        if app.quit_requested:
            running = False

        delta_time = clock.tick(60) / 1000
        app.update(delta_time)

        if on_splash:

            screens.draw_title(screen)

        elif courrent_screen == Screen.MENU:

            screens.draw_menu(screen, selected)

        elif courrent_screen == Screen.HIGHSCORES:

            screens.draw_highscores(screen, highscore)

        elif courrent_screen == Screen.INSTRUCTIONS:

            screens.draw_instruction(screen)

        elif courrent_screen == Screen.PLAY:

            if renderer.CORRIDOR is None:
                renderer.load_play_assets(courrent_theme)

            screens.draw_play(screen, engine, session,
                              displayed_player_x, displayed_player_y,
                              displayed_ghosts, HUD_HEIGHT, cell_size,
                              offset)

        elif courrent_screen == Screen.GAME_OVER:

            screens.draw_game_over(screen)

        elif courrent_screen == Screen.PLAYER_NAME:

            screens.draw_player_name(screen, player_name, session.score)

        elif courrent_screen == Screen.VICTORY:

            screens.draw_victory(screen)

        elif courrent_screen == Screen.PAUSE:

            screens.draw_play(screen, engine, session,
                              displayed_player_x, displayed_player_y,
                              displayed_ghosts, HUD_HEIGHT, cell_size,
                              offset)
            screens.draw_pause(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    run("config.json")
