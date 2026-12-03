
# Draw a Play button so the player can start or restart.
import pygame


class Button:
    def __init__(self, game):
        self.screen = game.screen
        self.stats = game.stats
        self.screen_rect = self.screen.get_rect()

        self.rect = pygame.Rect(0, 0, 220, 65)
        self.rect.center = self.screen_rect.center

        self.title_font = pygame.font.SysFont(None, 55)
        self.font = pygame.font.SysFont(None, 34)
        self.small_font = pygame.font.SysFont(None, 27)

    def draw(self):
        title = "GAME OVER" if self.stats.has_played else "ALIEN INVASION"

        title_image = self.title_font.render(title, True, (240, 240, 255))
        title_rect = title_image.get_rect(center=(self.screen_rect.centerx, self.rect.y - 70))
        self.screen.blit(title_image, title_rect)

        pygame.draw.rect(self.screen, (40, 165, 95), self.rect, border_radius=12)

        image = self.font.render("PLAY", True, (255, 255, 255))
        self.screen.blit(image, image.get_rect(center=self.rect.center))

        instructions = self.small_font.render(
            "Left/Right: move    Space: shoot    P: play    Esc: quit",
            True, (230, 230, 230)
        )
        self.screen.blit(instructions, instructions.get_rect(
            center=(self.screen_rect.centerx, self.rect.bottom + 55)
        ))
