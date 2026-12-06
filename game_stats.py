class GameStats:
    """Track the player's remaining ships."""

    def __init__(self, settings):
        self.settings = settings
        self.reset_stats()

    def reset_stats(self):
        """Restore the starting ship count for a new game."""
        self.ships_left = self.settings.ship_limit
