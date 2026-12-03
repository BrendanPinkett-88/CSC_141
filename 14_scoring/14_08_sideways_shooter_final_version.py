# game over


import pygame
import sys




screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Sideways Shooter")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


ship_hits = 0   
alien_ship_hits = 0
max_hits = 3


class Ship:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.image = pygame.image.load("code_jam/media/spaceship.png")
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.rect = self.image.get_rect()
        self.rect.left = 20
        self.rect.centery = 300
        self.speed = 5
        self.moving_up = False
        self.moving_down = False
        self.clock.tick(60)

        pygame.mixer.init()
        
        
        pygame.mixer.music.load("code_jam/media/aileninvasion.mp3")
        pygame.mixer.music.set_volume(0.8)
        pygame.mixer.music.play(-1)

    def update(self):
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed
        if self.moving_down and self.rect.bottom < 600:
            self.rect.y += self.speed
        self.clock.tick(60)

    def draw(self):
        screen.blit(self.image, self.rect)



class Bullet(pygame.sprite.Sprite):
    def __init__(self, ship):
        super().__init__()
        self.image = pygame.Surface((15, 5))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.left = ship.rect.right
        self.rect.centery = ship.rect.centery
        self.speed = 8

    def update(self):
        self.rect.x += self.speed
        if self.rect.left > 800:
            self.kill()



class Alien(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("code_jam/media/alien.png")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 2

    def update(self):
        self.rect.x -= self.speed



ship = Ship()
bullets = pygame.sprite.Group()
aliens = pygame.sprite.Group()


for row in range(10):
    for column in range(20):
        x = 450 + column * 65
        y = 30 + row * 55
        aliens.add(Alien(x, y))



font = pygame.font.SysFont(None, 30)

def show_stats():
    ship_text = font.render(
        f"Ship Hits: {ship_hits}", True, WHITE
    )
    alien_text = font.render(
        f"Aliens Hitting Ship: {alien_ship_hits}",
        True, WHITE
    )
    point_text = font.render(
        f"shooting aliens: {len(aliens)}", True, WHITE
    )
    screen.blit(ship_text, (10, 10))
    screen.blit(alien_text, (10, 40))
    screen.blit(point_text, (10, 70))



while True:
    
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                ship.moving_up = True
            elif event.key == pygame.K_DOWN:
                ship.moving_down = True
            elif event.key == pygame.K_SPACE:
                bullets.add(Bullet(ship))

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                ship.moving_up = False
            elif event.key == pygame.K_DOWN:
                ship.moving_down = False

     
    ship.update()
    bullets.update()
    aliens.update()

    background = pygame.image.load("code_jam/media/background_space.png")
    screen.fill(background.get_at((0, 0)))

    pygame.sprite.groupcollide(
        bullets, aliens, True, True
    )

    
    hit_aliens = pygame.sprite.spritecollide(
        ship, aliens, True
    )

    if hit_aliens:
        alien_ship_hits += len(hit_aliens)
        ship_hits += len(hit_aliens)


    if ship_hits >= max_hits:
        print("Game Over! The ship was hit 3 times.")
        pygame.quit()
        sys.exit()

    
    screen.fill(BLACK)

    ship.draw()
    bullets.draw(screen)
    aliens.draw(screen)
    show_stats()
    pygame.display.flip()


    class Settings:

     def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (20, 20, 30)

        
        self.ship_speed = 5
        self.bullet_speed = 8
        self.alien_speed = 2

        
        self.speedup_scale = 1.2

        
        self.alien_points = 10

    def increase_speed(self):
        """Increase game speed as the player scores."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

class Ship:
    """Manage the player's ship."""

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load("ship.bmp")
        self.image = pygame.transform.scale(
            self.image, (60, 60)
        )

        self.rect = self.image.get_rect()
        self.rect.left = 20
        self.rect.centery = self.screen.get_rect().centery

        self.y = float(self.rect.y)

        self.moving_up = False
        self.moving_down = False

    def update(self):
        """Move the ship up and down."""
        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.ship_speed

        if self.moving_down and self.rect.bottom < 600:
            self.y += self.settings.ship_speed

        self.rect.y = self.y

    def draw(self):
        """Draw the ship."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Return the ship to its starting position."""
        self.rect.centery = 300
        self.y = float(self.rect.y)

class Alien:
    """Create an alien target."""

    def __init__(self, x, y, speed):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.speed = speed
        self.color = (0, 255, 0)

    def update(self):
        self.rect.x -= self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)


class Bullet:
    """Create bullets fired by the ship."""

    def __init__(self, ship, speed):
        self.rect = pygame.Rect(
            ship.rect.right, ship.rect.centery - 3, 15, 6
        )
        self.speed = speed

    def update(self):
        self.rect.x += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 255, 0), self.rect)


class SidewaysShooter:
    """Main game class."""

    def __init__(self):
        pygame.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width,
             self.settings.screen_height)
        )

        pygame.display.set_caption("Sideways Shooter")

        self.clock = pygame.time.Clock()

        self.ship = Ship(self)

        self.bullets = []
        self.aliens = []

        self.score = 0
        self.ship_hits = 0
        self.max_hits = 3

        self.game_active = False

        self.font = pygame.font.SysFont(None, 36)
        self.button_font = pygame.font.SysFont(None, 48)

        # Play button
        self.play_button = pygame.Rect(325, 260, 150, 60)

        self._create_aliens()

    def _create_aliens(self):
        """Create a fleet of aliens."""
        self.aliens = []

        for row in range(8):
            alien = Alien(
                750,
                40 + row * 65,
                self.settings.alien_speed
            )
            self.aliens.append(alien)

    def _start_game(self):
        """Start or restart the game."""
        self.score = 0
        self.ship_hits = 0

        self.settings = Settings()

        self.bullets = []
        self.ship.center_ship()

        self._create_aliens()

        self.game_active = True
        pygame.mouse.set_visible(False)

    def _check_events(self):
        """Check keyboard and mouse input."""
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = True

                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = True

                elif event.key == pygame.K_SPACE:
                    if self.game_active:
                        bullet = Bullet(
                            self.ship,
                            self.settings.bullet_speed
                        )
                        self.bullets.append(bullet)

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = False

                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.play_button.collidepoint(event.pos):
                    if not self.game_active:
                        self._start_game()

    def _update_bullets(self):
        """Move bullets and check for collisions."""
        for bullet in self.bullets[:]:
            bullet.update()

            if bullet.rect.left > self.settings.screen_width:
                self.bullets.remove(bullet)
                continue

            for alien in self.aliens[:]:
                if bullet.rect.colliderect(alien.rect):
                    self.bullets.remove(bullet)
                    self.aliens.remove(alien)

                    self.score += self.settings.alien_points

                    
                    if self.score % 50 == 0:
                        self.settings.increase_speed()

                        for remaining_alien in self.aliens:
                            remaining_alien.speed *= (
                                self.settings.speedup_scale
                            )

                    break

    def _update_aliens(self):
        """Move aliens toward the ship."""
        for alien in self.aliens[:]:
            alien.update()

            # Check if alien reaches the ship
            if alien.rect.colliderect(self.ship.rect):
                self.aliens.remove(alien)
                self.ship_hits += 1

                if self.ship_hits >= self.max_hits:
                    self._end_game()

            elif alien.rect.left <= 0:
                self.aliens.remove(alien)
                self.ship_hits += 1

                if self.ship_hits >= self.max_hits:
                    self._end_game()

        # Create a new fleet when all aliens are destroyed
        if not self.aliens and self.game_active:
            self._create_aliens()

    def _end_game(self):
        """End the game."""
        self.game_active = False
        pygame.mouse.set_visible(True)

    def _draw_play_button(self):
        """Draw the Play button."""
        pygame.draw.rect(
            self.screen,
            (0, 180, 0),
            self.play_button
        )

        text = self.button_font.render(
            "PLAY", True, (255, 255, 255)
        )

        text_rect = text.get_rect(
            center=self.play_button.center
        )

        self.screen.blit(text, text_rect)

    def _draw_stats(self):
        """Display the score and ship hits."""
        score_text = self.font.render(
            f"Score: {self.score}", True, (255, 255, 255)
        )

        hits_text = self.font.render(
            f"Ship Hits: {self.ship_hits}/{self.max_hits}",
            True, (255, 255, 255)
        )

        self.screen.blit(score_text, (10, 10))
        self.screen.blit(hits_text, (10, 45))

    def _update_screen(self):
        """Draw everything on the screen."""
        self.screen.fill(self.settings.bg_color)

        if self.game_active:
            self.ship.draw()

            for bullet in self.bullets:
                bullet.draw(self.screen)

            for alien in self.aliens:
                alien.draw(self.screen)

            self._draw_stats()

        else:
            self._draw_play_button()

            if self.ship_hits >= self.max_hits:
                game_over = self.font.render(
                    "GAME OVER! Try Again.",
                    True, (255, 255, 255)
                )

                self.screen.blit(
                    game_over,
                    game_over.get_rect(center=(400, 200))
                )

        pygame.display.flip()

    def run_game(self):
        """Run the game."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(60)


if __name__ == "__main__":
    game = SidewaysShooter()
    game.run_game()
