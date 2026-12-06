from pathlib import Path

import pygame


class Ship:
    """Load, position, and draw the player's recovery ship."""

    def __init__(self, screen, width):
        self.screen = screen

        # Find the image relative to this file.
        image_path = Path(__file__).resolve().parent / "assets" / "images" / "ship.png"
        image = pygame.image.load(image_path).convert_alpha()

        # Resize the image without stretching it.
        height = round(image.get_height() * width / image.get_width())
        self.image = pygame.transform.smoothscale(image, (width, height))

        # Align the ship's bottom midpoint with the window's bottom midpoint.
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen.get_rect().midbottom

        # Keep the fractional position separately from the drawing rectangle.
        self.x = float(self.rect.x)
        self.moving_left = False
        self.moving_right = False

    def update(self, speed):
        """Move the ship horizontally and keep it inside the window."""
        if self.moving_right:
            self.x += speed
        if self.moving_left:
            self.x -= speed

        # Clamp the ship's left edge so its entire rectangle stays on screen.
        max_x = self.screen.get_width() - self.rect.width
        self.x = max(0.0, min(self.x, max_x))
        self.rect.x = int(self.x)

    def blitme(self):
        """Draw the ship at its current position."""
        self.screen.blit(self.image, self.rect)
