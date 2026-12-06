import sys

import pygame

from settings import Settings
from ship import Ship


class OrbitalSalvage:
    """Manage game resources and behavior."""

    def __init__(self):
        # Initialize Pygame before creating the window.
        pygame.init()

        # Create one settings object for this game.
        self.settings = Settings()

        # Create a clock to control how fast the game loop runs.
        self.clock = pygame.time.Clock()

        # Open the window using the configured dimensions.
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Orbital Salvage")
        self.ship = Ship(self.screen, self.settings.ship_width)

    def run_game(self):
        """Run the game loop until the window closes."""
        while True:
            self._check_events()
            self._update_screen()

            # Limit the loop to about 60 frames per second.
            self.clock.tick(60)

    def _check_events(self):
        """Handle pending window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    def _update_screen(self):
        """Draw and present the current frame."""
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        pygame.display.flip()


# Start the game only when this file is run directly.
if __name__ == "__main__":
    game = OrbitalSalvage()
    game.run_game()
