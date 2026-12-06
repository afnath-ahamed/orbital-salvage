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

        # Alien probe dimensions and scoring.
        self.alien_width = 80
        self.probe_points = 50

        # Fleet speed is measured in pixels per update.
        self.alien_base_speed = 1.0
        self.alien_speed_multiplier = 1.1
        self.alien_max_speed = 3.0
        self.fleet_drop = 10

        # Starting ships and the pause after losing one.
        self.ship_limit = 3
        self.respawn_delay_ms = 500

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Restore the starting fleet speed for a new round."""
        self.alien_speed = self.alien_base_speed

    def increase_difficulty(self):
        """Speed up the next fleet within the configured limit."""
        self.alien_speed = min(
            self.alien_speed * self.alien_speed_multiplier,
            self.alien_max_speed,
        )
