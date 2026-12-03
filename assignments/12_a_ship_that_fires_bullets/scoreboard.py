
# Show the player's score, level, and remaining lives.
import pygame


class Scoreboard:
    def __init__(self, game):
        self.screen = game.screen
        self.stats = game.stats
        self.font = pygame.font.SysFont(None, 30)

    def draw(self):
        message = (
            f"Score: {self.stats.score}    "
            f"High: {self.stats.high_score}    "
            f"Level: {self.stats.level}    "
            f"Lives: {self.stats.ships_left}"
        )

        image = self.font.render(message, True, (240, 240, 255))
        self.screen.blit(image, (20, 15))
