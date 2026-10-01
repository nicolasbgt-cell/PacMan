import pygame


def resize_picture(image: pygame.Surface,
                   size: tuple[int, int]) -> pygame.Surface:

    """Return the picture scaled to the given size."""

    return pygame.transform.scale(image, size)
