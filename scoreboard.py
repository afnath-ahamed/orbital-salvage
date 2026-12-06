import pygame


class Scoreboard:
    """Prepare and draw the level, scores, and remaining ships."""

    def __init__(self, screen, stats, ship_image):
        self.screen = screen
        self.stats = stats
        self.font = pygame.font.Font(None, 48)

        icon_width = 24
        icon_height = round(ship_image.get_height() * icon_width / ship_image.get_width())
        self.ship_icon = pygame.transform.smoothscale(
            ship_image, (icon_width, icon_height)
        )

        self.prep_score()
        self.prep_high_score()
        self.prep_level()

    def prep_score(self):
        """Render the exact score and align it to the upper-right corner."""
        score_text = f"Score: {self.stats.score:,}"
        self.score_image = self.font.render(score_text, True, (30, 30, 30))
        self.score_rect = self.score_image.get_rect(
            topright=(self.screen.get_width() - 20, 20)
        )

    def prep_high_score(self):
        """Render the exact high score at the top center."""
        high_score_text = f"Best: {self.stats.high_score:,}"
        self.high_score_image = self.font.render(
            high_score_text, True, (30, 30, 30)
        )
        self.high_score_rect = self.high_score_image.get_rect(
            midtop=(self.screen.get_rect().centerx, self.score_rect.top)
        )

    def prep_level(self):
        """Render the current level in the upper-left corner."""
        level_text = f"Level: {self.stats.level:,}"
        self.level_image = self.font.render(level_text, True, (30, 30, 30))
        self.level_rect = self.level_image.get_rect(
            topleft=(20, self.score_rect.top)
        )

    def show_score(self):
        """Draw the prepared HUD images."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.show_ships()

    def show_ships(self):
        """Draw one icon per remaining ship beside the level label."""
        start_x = self.level_rect.right + 16
        stride = self.ship_icon.get_width() + 6
        y = self.level_rect.centery - self.ship_icon.get_height() // 2

        for index in range(self.stats.ships_left):
            self.screen.blit(self.ship_icon, (start_x + index * stride, y))
