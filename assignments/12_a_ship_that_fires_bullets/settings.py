
# Game settings for the Alien Invasion project.
class Settings:
    def __init__(self):
        self.screen_width = 900
        self.screen_height = 650
        self.bg_color = (15, 20, 40)
        self.ship_limit = 3
        self.bullet_width = 4
        self.bullet_height = 16
        self.bullet_color = (255, 235, 70)
        self.bullets_allowed = 3
        self.fleet_drop_speed = 20
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed = 5
        self.bullet_speed = 9
        self.alien_speed = 1
        self.alien_points = 10
        self.fleet_direction = 1

    def increase_speed(self):
        self.ship_speed *= 1.1
        self.bullet_speed *= 1.1
        self.alien_speed *= 1.2
        self.alien_points += 5
        self.fleet_direction = 1
