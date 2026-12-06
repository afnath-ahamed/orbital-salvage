import sys

import pygame

from alien import Alien, load_alien_image
from pulse import Pulse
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
        self.pulses = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

    def run_game(self):
        """Run the game loop until the window closes."""
        while True:
            self._check_events()
            self.ship.update(self.settings.ship_speed)
            self._update_pulses()
            self._update_screen()

            # Limit the loop to about 60 frames per second.
            self.clock.tick(60)

    def _check_events(self):
        """Handle pending window and keyboard events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # Shut down Pygame before exiting Python.
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """Start movement or exit when a key is pressed."""
        # A movement flag stays on so ship.update() can move the ship each frame.
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_pulse()
        elif event.key in (pygame.K_q, pygame.K_ESCAPE):
            pygame.quit()
            sys.exit()

    def _check_keyup_events(self, event):
        """Stop movement in the released direction."""
        # Clear only the released direction. The other arrow may still be held.
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_pulse(self):
        """Add a pulse when there is room in the group."""
        if len(self.pulses) < self.settings.pulses_allowed:
            self.pulses.add(Pulse(self.settings, self.ship.rect.midtop))

    def _update_pulses(self):
        """Move every pulse and remove pulses that have left the window."""
        self.pulses.update()

        # sprites() returns a list, so removing from the group is safe here.
        for pulse in self.pulses.sprites():
            if pulse.rect.bottom <= 0:
                self.pulses.remove(pulse)

    def _create_fleet(self):
        """Fill the playfield with evenly spaced alien probes."""
        image = load_alien_image(self.settings.alien_width)
        alien_width, alien_height = image.get_size()

        # Leave a margin on the right and room above the recovery ship.
        last_x = self.screen.get_width() - 2 * alien_width
        last_y = self.ship.rect.top - 2 * alien_height

        for y in range(alien_height, last_y + 1, 2 * alien_height):
            for x in range(alien_width, last_x + 1, 2 * alien_width):
                self.aliens.add(Alien(image, (x, y)))

    def _update_screen(self):
        """Draw and present the current frame."""
        self.screen.fill(self.settings.bg_color)
        for pulse in self.pulses:
            pulse.draw(self.screen)
        self.ship.blitme()
        self.aliens.draw(self.screen)
        pygame.display.flip()


# Start the game only when this file is run directly.
if __name__ == "__main__":
    game = OrbitalSalvage()
    game.run_game()
