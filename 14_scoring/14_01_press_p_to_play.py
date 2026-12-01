#press p to play

import pygame
import sys

def _start_game(self):
    """Start a new game."""
    if not self.stats.game_active:
        
        self.stats.reset_stats()
        self.stats.game_active = True

        
        self.aliens.empty()
        self.bullets.empty()

        
        self._create_fleet()
        self.ship.center_ship()

        
        pygame.mouse.set_visible(False)

        def _check_play_button(self, mouse_pos):
            button_clicked = self.play_button.rect.collidepoint(mouse_pos)

    if button_clicked and not self.stats.game_active:
        self._start_game()


def _check_keydown_events(self, event):
    

    if event.key == pygame.K_RIGHT:
        self.ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        self.ship.moving_left = True
    elif event.key == pygame.K_UP:
        self.ship.moving_up = True
    elif event.key == pygame.K_DOWN:
        self.ship.moving_down = True
    elif event.key == pygame.K_p:
        self._start_game()