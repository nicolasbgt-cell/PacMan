from pacman.testing.fake_application import FakeApplication
from pacman.presentation.theme import Theme
from pacman.presentation import renderer
import pygame


app = FakeApplication()
session = app.session_snapshot()
engine = app.engine_snapshot()

pygame.init()
screen = pygame.display.set_mode((1024, 1024))
running = True

courrent_theme = Theme.THEME_RED

renderer.load_menu_assets(courrent_theme)

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_t:
                if courrent_theme == Theme.THEME_RED:
                    courrent_theme = Theme.THEME_BLUE
                else:
                    courrent_theme = Theme.THEME_RED

                renderer.load_menu_assets(courrent_theme)

    screen.blit(renderer.MENU_BACKGROUND, (0, 0))
    elapsed = pygame.time.get_ticks()

    if (elapsed // 1000) % 2 == 0:
        screen.blit(renderer.MENU_SUBTITLE, (0, 0))
    else:
        pass

    pygame.display.flip()
