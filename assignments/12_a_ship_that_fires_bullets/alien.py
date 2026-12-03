
# Create an alien that moves across the screen.
import pygame


class Alien(pygame.sprite.Sprite):
    def __init__(self, game):
        super().__init__()

        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.Surface((50, 40), pygame.SRCALPHA)

        # Draw the alien.
        pygame.draw.ellipse(self.image, (80, 230, 120), (4, 5, 42, 30))
        pygame.draw.circle(self.image, (15, 30, 40), (18, 20), 5)
        pygame.draw.circle(self.image, (15, 30, 40), (32, 20), 5)

        self.rect = self.image.get_rect()
        self.x = float(self.rect.x)

    def update(self):
        # Move the alien left or right.
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = int(self.x)

    def check_edges(self):
        # Check if the alien reaches the edge.
        return self.rect.right >= self.screen.get_rect().right or self.rect.left <= 0
