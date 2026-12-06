class Settings:
    """Store the game's configuration values."""

    def __init__(self):
        # Window dimensions in pixels.
        self.screen_width = 1200
        self.screen_height = 800

        # RGB values for a light-gray background.
        self.bg_color = (230, 230, 230)

        # Ship width in pixels. The image's proportions determine its height.
        self.ship_width = 96

        # Horizontal movement in pixels per update.
        self.ship_speed = 1.5
