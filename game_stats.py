class GameStats:
    """Track the player's ships, level, and scores."""

    def __init__(self, settings):
        self.settings = settings
        self.high_score = 0
        self.reset_stats()

    def reset_stats(self):
        """Reset the statistics for a fresh round."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def update_high_score(self):
        """Update the record and report whether it changed."""
        if self.score > self.high_score:
            self.high_score = self.score
            return True

        return False
