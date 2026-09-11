import pygame


def resize_picture(image: pygame.Surface,
                   size: tuple[int, int]) -> pygame.Surface:

        return pygame.transform.scale(image, size)