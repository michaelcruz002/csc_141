
# Create the player's ship and let it move left and right.
import pygame


class Ship:
    def __init__(self, game):
        self.screen = game.screen
        self.settings = game.settings
        self.screen_rect = self.screen.get_rect()

        self.image = pygame.Surface((60, 50), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, (60, 180, 255), [(30, 0), (0, 48), (60, 48)])
        pygame.draw.polygon(self.image, (220, 240, 255), [(30, 12), (20, 40), (40, 40)])
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 10
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.x = max(0, min(self.x, self.screen_rect.width - self.rect.width))
        self.rect.x = int(self.x)

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 10
        self.x = float(self.rect.x)
        self.moving_right = False
        self.moving_left = False

    def draw(self):
        self.screen.blit(self.image, self.rect)
