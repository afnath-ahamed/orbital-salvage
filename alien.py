from pathlib import Path

import pygame
from pygame.sprite import Sprite


def load_alien_image(width):
    """Load and scale the transparent probe image."""
    image_path = Path(__file__).resolve().parent / "assets" / "images" / "alien.png"
    image = pygame.image.load(image_path).convert_alpha()
    height = round(image.get_height() * width / image.get_width())
    return pygame.transform.smoothscale(image, (width, height))


class Alien(Sprite):
    """Represent one alien probe at a given position."""

    def __init__(self, image, position):
        super().__init__()
        self.image = image

        # Give each probe its own rectangle for positioning.
        self.rect = self.image.get_rect(topleft=position)
        self.x = float(self.rect.x)

    def update(self, distance):
        """Move horizontally by the distance chosen for the fleet."""
        self.x += distance
        self.rect.x = int(self.x)
