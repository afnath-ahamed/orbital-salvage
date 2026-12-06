import pygame


class Scoreboard:
    """Prepare and draw the level and scores."""

    def __init__(self, screen, stats):
        self.screen = screen
        self.stats = stats
        self.font = pygame.font.Font(None, 48)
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
