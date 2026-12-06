import pygame
from pygame.sprite import Sprite


class Pulse(Sprite):
    """Move and draw one recovery pulse."""

    def __init__(self, settings, origin):
        super().__init__()
        self.speed = settings.pulse_speed
        self.color = settings.pulse_color
        self.rect = pygame.Rect(0, 0, settings.pulse_width, settings.pulse_height)

        # Start just above the ship and keep a precise vertical position.
        self.rect.midbottom = origin
        self.y = float(self.rect.y)

    def update(self):
        """Move upward by reducing the vertical coordinate."""
        self.y -= self.speed
        self.rect.y = int(self.y)

    def draw(self, screen):
        """Draw the pulse as a rectangle."""
        pygame.draw.rect(screen, self.color, self.rect)
