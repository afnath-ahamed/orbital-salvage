import sys

import pygame

from alien import Alien, load_alien_image
from button import Button
from game_stats import GameStats
from pulse import Pulse
from scoreboard import Scoreboard
from settings import Settings
from ship import Ship
from storage import ScoreStorage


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
        self.stats = GameStats(self.settings)
        self.storage = ScoreStorage()
        self.stats.high_score = self.storage.load_high_score()
        self.game_active = False
        self.respawn_until = 0
        self.ship = Ship(self.screen, self.settings.ship_width)
        self.scoreboard = Scoreboard(self.screen, self.stats, self.ship.image)
        self.pulses = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.fleet_direction = 1  # 1 moves right, -1 moves left.
        self._create_fleet()
        self.play_button = Button(self.screen, "Play")
        pygame.mouse.set_visible(True)

    def run_game(self):
        """Run the game loop until the window closes."""
        while True:
            self._check_events()
            if self._gameplay_ready():
                self.ship.update(self.settings.ship_speed)
                self._update_pulses()
                self._update_aliens()
                self._check_pulse_alien_collisions()
                self._check_ship_damage()
            self._update_screen()

            # Limit the loop to about 60 frames per second.
            self.clock.tick(60)

    def _gameplay_ready(self):
        """Return whether the round is active and the respawn pause has ended."""
        return (
            self.game_active
            and pygame.time.get_ticks() >= self.respawn_until
        )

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
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.play_button.rect.collidepoint(event.pos):
                    self._start_game()

    def _check_keydown_events(self, event):
        """Start movement or exit when a key is pressed."""
        if event.key in (pygame.K_q, pygame.K_ESCAPE):
            pygame.quit()
            sys.exit()

        if event.key == pygame.K_RETURN:
            self._start_game()
            return

        if not self._gameplay_ready():
            return

        # A movement flag stays on so ship.update() can move the ship each frame.
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_pulse()

    def _check_keyup_events(self, event):
        """Stop movement in the released direction."""
        # Clear only the released direction. The other arrow may still be held.
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _start_game(self):
        """Start a fresh round from the Play screen or Game Over."""
        if self.game_active:
            return

        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.scoreboard.prep_score()
        self.scoreboard.prep_level()
        self.pulses.empty()
        self.aliens.empty()
        self.ship.center_ship()
        self.fleet_direction = 1
        self.respawn_until = 0
        self._create_fleet()

        pygame.display.set_caption("Orbital Salvage")
        pygame.mouse.set_visible(False)
        self.game_active = True

    def _fire_pulse(self):
        """Add a pulse when gameplay is ready and the group has room."""
        if not self._gameplay_ready():
            return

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

    def _update_aliens(self):
        """Move the fleet up to the leading edge, then turn if needed."""
        if not self.aliens:
            return

        if self.fleet_direction == 1:
            rightmost = max(alien.x + alien.rect.width for alien in self.aliens)
            room = self.screen.get_width() - rightmost
        else:
            room = min(alien.x for alien in self.aliens)

        speed = self.settings.alien_speed
        distance = min(speed, room) * self.fleet_direction
        self.aliens.update(distance)

        if speed >= room:
            self._change_fleet_direction()

    def _change_fleet_direction(self):
        """Drop every probe once and reverse the shared direction."""
        for alien in self.aliens:
            alien.rect.y += self.settings.fleet_drop

        self.fleet_direction *= -1

    def _check_pulse_alien_collisions(self):
        """Remove hit probes and rebuild the fleet when the last one is cleared."""
        collisions = pygame.sprite.groupcollide(
            self.pulses,
            self.aliens,
            True,
            True,
        )

        if collisions:
            hit_probes = set()
            for probes in collisions.values():
                hit_probes.update(probes)

            self.stats.score += self.settings.probe_points * len(hit_probes)
            self.scoreboard.prep_score()
            if self.stats.update_high_score():
                self.scoreboard.prep_high_score()
                try:
                    self.storage.save_high_score(self.stats.high_score)
                except OSError as error:
                    print(f"Unable to save high score: {error}", file=sys.stderr)

        if collisions and not self.aliens:
            self.pulses.empty()
            self.fleet_direction = 1
            self._create_fleet()
            self.settings.increase_difficulty()
            self.stats.level += 1
            self.scoreboard.prep_level()

    def _check_ship_damage(self):
        """Check whether the ship or the bottom edge was reached."""
        ship_hit = pygame.sprite.spritecollideany(self.ship, self.aliens) is not None
        bottom_reached = any(
            alien.rect.bottom >= self.screen.get_height()
            for alien in self.aliens
        )
        if ship_hit or bottom_reached:
            self._ship_hit()

    def _ship_hit(self):
        """Deduct one ship, then respawn or end the round."""
        self.stats.ships_left -= 1
        self.pulses.empty()
        self.aliens.empty()
        self.ship.center_ship()

        if self.stats.ships_left == 0:
            self.game_active = False
            pygame.display.set_caption("Orbital Salvage — Game Over")
            pygame.mouse.set_visible(True)
            return

        self.fleet_direction = 1
        self._create_fleet()
        self.respawn_until = pygame.time.get_ticks() + self.settings.respawn_delay_ms

    def _update_screen(self):
        """Draw and present the current frame."""
        self.screen.fill(self.settings.bg_color)
        for pulse in self.pulses:
            pulse.draw(self.screen)
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.scoreboard.show_score()
        if not self.game_active:
            self.play_button.draw_button()
        pygame.display.flip()


# Start the game only when this file is run directly.
if __name__ == "__main__":
    game = OrbitalSalvage()
    game.run_game()
