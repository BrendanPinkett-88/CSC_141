# refactoring

import pygame
import sys


def _check_bullet_alien_collisions(self):
    """Respond to bullet-alien collisions."""
    collisions = pygame.sprite.groupcollide(
        self.bullets, self.aliens, True, True
    )

    if collisions:
        for aliens in collisions.values():
            self.stats.score += (
                self.settings.alien_points * len(aliens)
            )

        self.sb.prep_score()
        self.sb.check_high_score()

    if not self.aliens:
        self.bullets.empty()
        self._start_new_level()


def _start_new_level(self):
    """Start a new level."""
    self.stats.level += 1
    self.sb.prep_level()

    self.settings.increase_speed()

    self.aliens.empty()
    self._create_fleet()


def __init__(self, ai_game):
    """Initialize scoreboard attributes."""
    self.ai_game = ai_game
    self.screen = ai_game.screen
    self.screen_rect = self.screen.get_rect()
    self.settings = ai_game.settings
    self.stats = ai_game.stats

    self.text_color = (30, 30, 30)
    self.font = pygame.font.SysFont(None, 48)

    self.prep_images()

def prep_images(self):
    """Prepare all scoreboard images."""
    self.prep_score()
    self.prep_high_score()
    self.prep_level()
    self.prep_ships()

def _check_play_button(self, mouse_pos):
    """Start a new game when Play is clicked."""
    button_clicked = self.play_button.rect.collidepoint(
        mouse_pos
    )

    if button_clicked and not self.stats.game_active:
        self._start_game()


def _start_game(self):
    """Start a new game."""
    self.settings.initialize_dynamic_settings()

    self.stats.reset_stats()
    self.stats.game_active = True

    self.sb.prep_images()

    self.aliens.empty()
    self.bullets.empty()

    self._create_fleet()
    self.ship.center_ship()

    pygame.mouse.set_visible(False)