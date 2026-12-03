
# Create bullets that travel upward from the ship.
import pygame


class Bullet(pygame.sprite.Sprite):
    def __init__(self, game):
        super().__init__()
        self.settings = game.settings

        self.image = pygame.Surface((self.settings.bullet_width, self.settings.bullet_height))
        self.image.fill(self.settings.bullet_color)

        self.rect = self.image.get_rect()
        self.rect.midbottom = game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.bullet_speed
        self.rect.y = int(self.y)
