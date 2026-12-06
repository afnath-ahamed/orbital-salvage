import pygame


class Scoreboard:
    """Prepare and draw the current score."""

    def __init__(self, screen, stats):
        self.screen = screen
        self.stats = stats
        self.font = pygame.font.Font(None, 48)
        self.prep_score()

    def prep_score(self):
        """Render the exact score and align it to the upper-right corner."""
        score_text = f"Score: {self.stats.score:,}"
        self.score_image = self.font.render(score_text, True, (30, 30, 30))
        self.score_rect = self.score_image.get_rect(
            topright=(self.screen.get_width() - 20, 20)
        )

    def show_score(self):
        """Draw the prepared score image."""
        self.screen.blit(self.score_image, self.score_rect)
