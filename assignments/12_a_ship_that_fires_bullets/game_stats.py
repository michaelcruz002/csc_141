
# Keep track of lives, score, level, and high score.
class GameStats:
    def __init__(self, game):
        self.settings = game.settings
        self.game_active = False
        self.has_played = False
        self.high_score = 0
        self.reset_stats()

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
