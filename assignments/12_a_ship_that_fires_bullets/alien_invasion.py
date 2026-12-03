
# Alien Invasion: Move the ship, shoot aliens, and earn points.
import sys
from pathlib import Path
import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button


class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion")
        self.clock = pygame.time.Clock()

        self.stats = GameStats(self)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.scoreboard = Scoreboard(self)
        self.play_button = Button(self)

        self._load_sounds()
        self._create_fleet()

    def _load_sounds(self):
        self.sounds = {}

        if pygame.mixer.get_init():
            folder = Path(__file__).resolve().parent

            for name in ("laser", "alien_hit", "ship_hit"):
                try:
                    self.sounds[name] = pygame.mixer.Sound(
                        str(folder / (name + ".wav"))
                    )
                    self.sounds[name].set_volume(0.4)
                except (FileNotFoundError, pygame.error):
                    print("Sound file missing:", name + ".wav")

    def _play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    def run_game(self):
        while True:
            self._check_events()

            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.ship.moving_right = True

                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.ship.moving_left = True

                elif event.key == pygame.K_SPACE and self.stats.game_active:
                    self._fire_bullet()

                elif event.key == pygame.K_p and not self.stats.game_active:
                    self._start_game()

                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            elif event.type == pygame.KEYUP:
                if event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.ship.moving_right = False

                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.ship.moving_left = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not self.stats.game_active and self.play_button.rect.collidepoint(event.pos):
                    self._start_game()

    def _start_game(self):
        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.stats.game_active = True
        self.stats.has_played = True

        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()

        pygame.mouse.set_visible(False)

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self))
            self._play_sound("laser")

    def _update_bullets(self):
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom < 0:
                self.bullets.remove(bullet)

        hits = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )

        if hits:
            for hit_aliens in hits.values():
                self.stats.score += len(hit_aliens) * self.settings.alien_points

            if self.stats.score > self.stats.high_score:
                self.stats.high_score = self.stats.score

            self._play_sound("alien_hit")

        if not self.aliens:
            self.bullets.empty()
            self.settings.increase_speed()
            self.stats.level += 1
            self._create_fleet()

    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        columns = (self.settings.screen_width - 2 * alien_width) // (2 * alien_width)

        for row in range(3):
            for column in range(columns):
                alien = Alien(self)

                alien.x = float(alien_width + 2 * alien_width * column)
                alien.rect.x = int(alien.x)
                alien.rect.y = 70 + 2 * alien_height * row

                self.aliens.add(alien)

    def _update_aliens(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self.settings.fleet_direction *= -1

                for fleet_alien in self.aliens.sprites():
                    fleet_alien.rect.y += self.settings.fleet_drop_speed
                break

        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        elif any(alien.rect.bottom >= self.settings.screen_height for alien in self.aliens):
            self._ship_hit()

    def _ship_hit(self):
        self._play_sound("ship_hit")
        self.stats.ships_left -= 1

        if self.stats.ships_left > 0:
            self.aliens.empty()
            self.bullets.empty()
            self._create_fleet()
            self.ship.center_ship()
            pygame.time.wait(500)
        else:
            self.stats.game_active = False
            pygame.mouse.set_visible(True)

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)

        self.ship.draw()
        self.bullets.draw(self.screen)
        self.aliens.draw(self.screen)
        self.scoreboard.draw()

        if not self.stats.game_active:
            self.play_button.draw()

        pygame.display.flip()


if __name__ == "__main__":
    game = AlienInvasion()
    game.run_game()
