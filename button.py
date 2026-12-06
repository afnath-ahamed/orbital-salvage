import pygame


class Button:
    """Draw a centered button with a text label."""

    def __init__(self, screen, label):
        self.screen = screen
        self.color = (25, 84, 166)
        self.rect = pygame.Rect(0, 0, 200, 50)
        self.rect.center = screen.get_rect().center

        # Render the label once and center it inside the button.
        font = pygame.font.Font(None, 48)
        self.label_image = font.render(label, True, (255, 255, 255))
        self.label_rect = self.label_image.get_rect(center=self.rect.center)

    def draw_button(self):
        """Draw the button background and its label."""
        self.screen.fill(self.color, self.rect)
        self.screen.blit(self.label_image, self.label_rect)
