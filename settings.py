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

        # Settings for the pulses fired with Space.
        self.pulse_speed = 2.5
        self.pulse_width = 3
        self.pulse_height = 15
        self.pulse_color = (35, 90, 150)
        self.pulses_allowed = 4

        # Alien probe width in pixels.
        self.alien_width = 80

        # Fleet movement in pixels.
        self.alien_speed = 1.0  # Horizontal pixels per update
        self.fleet_drop = 10    # Vertical pixels per turn

        # Starting ships and the pause after losing one.
        self.ship_limit = 3
        self.respawn_delay_ms = 500
