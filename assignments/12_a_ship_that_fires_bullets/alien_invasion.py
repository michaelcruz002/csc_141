
# Alien Invasion Final: Side-scrolling shooter with sprites, music, and controller support.
import random
import sys
from pathlib import Path

import pygame

WIDTH = 960
HEIGHT = 600
FPS = 60
FOLDER = Path(__file__).resolve().parent


class Ship(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(str(FOLDER / "ship.png")).convert_alpha()
        self.rect = self.image.get_rect(center=(140, HEIGHT // 2))

    def move(self, x, y):
        self.rect.x += int(x * 6)
        self.rect.y += int(y * 6)
        self.rect.x = max(10, min(self.rect.x, WIDTH // 2 - self.rect.width))
        self.rect.y = max(55, min(self.rect.y, HEIGHT - self.rect.height - 10))


class Bullet(pygame.sprite.Sprite):
    def __init__(self, ship):
        super().__init__()
        self.image = pygame.Surface((22, 6))
        self.image.fill((255, 235, 90))
        self.rect = self.image.get_rect(midleft=ship.rect.midright)

    def update(self):
        self.rect.x += 13
        if self.rect.left > WIDTH:
            self.kill()


class Alien(pygame.sprite.Sprite):
    def __init__(self, speed):
        super().__init__()
        self.image = pygame.image.load(str(FOLDER / "alien.png")).convert_alpha()
        self.rect = self.image.get_rect(midleft=(WIDTH + 5, random.randint(90, HEIGHT - 65)))
        self.x = float(self.rect.x)
        self.speed = speed

    def update(self):
        self.x -= self.speed
        self.rect.x = int(self.x)


class Game:
    def __init__(self):
        pygame.init()
        pygame.joystick.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Alien Invasion - Side Scroller")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 32)
        self.big_font = pygame.font.SysFont(None, 72)
        self.ship = Ship()
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.playing = False
        self.game_over = False
        self.score = 0
        self.lives = 3
        self.last_shot = 0
        self.last_spawn = 0
        self.last_damage = 0
        self.joystick = None
        self.connect_controller()

        # Stars scroll left to create a moving background.
        self.stars = [[random.randrange(WIDTH), random.randrange(HEIGHT),
                       random.choice([1, 2, 3])] for _ in range(90)]

        self.sounds = {}
        if pygame.mixer.get_init():
            for name in ("laser", "alien_hit", "ship_hit"):
                try:
                    self.sounds[name] = pygame.mixer.Sound(str(FOLDER / (name + ".wav")))
                    self.sounds[name].set_volume(0.35)
                except (FileNotFoundError, pygame.error):
                    print("Could not load sound:", name)
            try:
                pygame.mixer.music.load(str(FOLDER / "music.wav"))
                pygame.mixer.music.set_volume(0.24)
                pygame.mixer.music.play(-1)
            except (FileNotFoundError, pygame.error):
                print("Could not load background music")

    def connect_controller(self):
        self.joystick = None
        if pygame.joystick.get_count() > 0:
            self.joystick = pygame.joystick.Joystick(0)
            self.joystick.init()
            print("Controller connected:", self.joystick.get_name())
        else:
            print("No controller connected. Keyboard works too.")

    def sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    def start(self):
        self.playing = True
        self.game_over = False
        self.score = 0
        self.lives = 3
        self.ship.rect.center = (140, HEIGHT // 2)
        self.aliens.empty()
        self.bullets.empty()
        self.last_spawn = pygame.time.get_ticks()
        self.last_shot = 0
        self.last_damage = 0

    def shoot(self):
        now = pygame.time.get_ticks()
        if self.playing and now - self.last_shot > 220 and len(self.bullets) < 6:
            self.bullets.add(Bullet(self.ship))
            self.last_shot = now
            self.sound("laser")

    def hurt(self):
        now = pygame.time.get_ticks()
        if now - self.last_damage < 650:
            return
        self.last_damage = now
        self.lives -= 1
        self.sound("ship_hit")
        if self.lives <= 0:
            self.playing = False
            self.game_over = True

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key in (pygame.K_RETURN, pygame.K_p) and not self.playing:
                    self.start()
            if event.type == pygame.JOYDEVICEADDED:
                self.connect_controller()
            if event.type == pygame.JOYDEVICEREMOVED:
                self.connect_controller()
            if event.type == pygame.JOYBUTTONDOWN:
                # A / Cross starts or shoots; a shoulder button also shoots.
                if event.button in (0, 5):
                    if self.playing:
                        self.shoot()
                    else:
                        self.start()
                if event.button in (7, 9) and not self.playing:
                    self.start()
            if event.type == pygame.MOUSEBUTTONDOWN and not self.playing:
                self.start()

    def movement(self):
        keys = pygame.key.get_pressed()
        x = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(keys[pygame.K_LEFT] or keys[pygame.K_a])
        y = int(keys[pygame.K_DOWN] or keys[pygame.K_s]) - int(keys[pygame.K_UP] or keys[pygame.K_w])
        firing = keys[pygame.K_SPACE]

        if self.joystick is not None and self.joystick.get_init():
            if self.joystick.get_numaxes() >= 2:
                axis_x = self.joystick.get_axis(0)
                axis_y = self.joystick.get_axis(1)
                if abs(axis_x) > 0.2:
                    x = axis_x
                if abs(axis_y) > 0.2:
                    y = axis_y
            if self.joystick.get_numhats() > 0:
                hat_x, hat_y = self.joystick.get_hat(0)
                if hat_x:
                    x = hat_x
                if hat_y:
                    y = -hat_y
            for button in (0, 5):
                if button < self.joystick.get_numbuttons() and self.joystick.get_button(button):
                    firing = True

        self.ship.move(x, y)
        if firing:
            self.shoot()

    def update(self):
        # A changing starfield makes the game scroll sideways.
        for star in self.stars:
            star[0] -= star[2]
            if star[0] < 0:
                star[0] = WIDTH
                star[1] = random.randrange(HEIGHT)

        if not self.playing:
            return

        self.movement()
        self.bullets.update()
        self.aliens.update()

        level = self.score // 100 + 1
        interval = max(300, 950 - level * 75)
        now = pygame.time.get_ticks()
        if now - self.last_spawn > interval:
            self.aliens.add(Alien(2.8 + level * 0.65))
            self.last_spawn = now

        hits = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        for aliens_hit in hits.values():
            self.score += 10 * len(aliens_hit)
            self.sound("alien_hit")

        if pygame.sprite.spritecollide(self.ship, self.aliens, True):
            self.hurt()

        for alien in list(self.aliens):
            if alien.rect.right < 0:
                alien.kill()
                self.hurt()

    def draw_text(self, words, font, y, color=(230, 245, 255)):
        image = font.render(words, True, color)
        rect = image.get_rect(center=(WIDTH // 2, y))
        self.screen.blit(image, rect)

    def draw(self):
        self.screen.fill((8, 13, 34))
        for x, y, size in self.stars:
            pygame.draw.circle(self.screen, (105 + size * 30, 140 + size * 20, 205),
                               (int(x), int(y)), max(1, size - 1))
        pygame.draw.line(self.screen, (25, 68, 100), (0, 52), (WIDTH, 52), 2)

        if self.playing:
            # Briefly blink the ship after getting hit.
            if pygame.time.get_ticks() - self.last_damage > 650 or (pygame.time.get_ticks() // 100) % 2:
                self.screen.blit(self.ship.image, self.ship.rect)
            self.bullets.draw(self.screen)
            self.aliens.draw(self.screen)
            level = self.score // 100 + 1
            hud = f"SCORE: {self.score}      LIVES: {self.lives}      LEVEL: {level}"
            self.screen.blit(self.font.render(hud, True, (245, 245, 255)), (20, 16))
        else:
            self.draw_text("ALIEN INVASION" if not self.game_over else "GAME OVER", self.big_font, 190)
            if self.game_over:
                self.draw_text(f"Final Score: {self.score}", self.font, 260)
            self.draw_text("Press ENTER or P to play", self.font, 330, (100, 235, 190))
            self.draw_text("Controller: A / Cross to start or shoot", self.font, 370)
            self.draw_text("WASD / Arrows: move     Space: shoot     Esc: quit", self.font, 410)

        pygame.display.flip()

    def run(self):
        while True:
            self.clock.tick(FPS)
            self.events()
            self.update()
            self.draw()


if __name__ == "__main__":
    Game().run()
