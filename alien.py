from pathlib import Path

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Represent one alien probe."""

    def __init__(self, width):
        super().__init__()

        # Load the PNG relative to this file and preserve transparency.
        image_path = Path(__file__).resolve().parent / "assets" / "images" / "alien.png"
        image = pygame.image.load(image_path).convert_alpha()

        # Scale the probe while keeping its proportions.
        height = round(image.get_height() * width / image.get_width())
        self.image = pygame.transform.smoothscale(image, (width, height))
        self.rect = self.image.get_rect()

        # Leave one sprite width and height of space from the window edges.
        self.rect.topleft = (self.rect.width, self.rect.height)
