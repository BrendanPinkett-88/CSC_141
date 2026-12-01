# expanding the game

import pygame
from pygame.sprite import Sprite

from alien_bullet import AlienBullet  
self.alien_bullets = pygame.sprite.Group()

class AlienBullet(Sprite):
    """A bullet fired by an alien."""

    def __init__(self, ai_game, alien):
        super().__init__()

        self.screen = ai_game.screen

        self.image = pygame.Surface((6, 15))
        self.image.fill((255, 0, 0))

        self.rect = self.image.get_rect()
        self.rect.midtop = alien.rect.midbottom

        self.y = float(self.rect.y)

        self.speed = 3

    def update(self):
        self.y += self.speed
        self.rect.y = self.y


    def _fire_alien_bullets(self):
        """Fire bullets from each alien."""
        for alien in self.aliens:
            bullet = AlienBullet(self, alien)
            self.alien_bullets.add(bullet)
    for alien in self.aliens:
        bullet = AlienBullet(self, alien)
        self.alien_bullets.add(bullet)  

    self.alien_shoot_timer = pygame.time.get_ticks()

    current_time = pygame.time.get_ticks()

if current_time - self.alien_shoot_timer >= 2000:
    self._fire_alien_bullets()
    self.alien_shoot_timer = current_time

    def _update_alien_bullets(self):
        """Update the position of alien bullets and check for collisions."""
        self.alien_bullets.update()


        for bullet in self.alien_bullets.copy():
            if bullet.rect.top >= self.settings.screen_height:
                self.alien_bullets.remove(bullet)

        if pygame.sprite.spritecollideany(
            self.ship, self.alien_bullets
        ):
            self._ship_hit()
    self.alien_bullets.update()


    for bullet in self.alien_bullets.copy():
        if bullet.rect.top >= self.settings.screen_height:
            self.alien_bullets.remove(bullet)


    if pygame.sprite.spritecollideany(
        self.ship, self.alien_bullets
    ):
        self._ship_hit()    

    self.alien_bullets.draw(self.screen)
    self._update_alien_bullets()

    def _update_screen(self):
    self.screen.fill(self.settings.bg_color)

    self.ship.blitme()
    self.aliens.draw(self.screen)
    self.bullets.draw(self.screen)
    self.alien_bullets.draw(self.screen)

    self.sb.show_score()

    pygame.display.flip()    