#difficulty levels

import pygame
import sys


class Settings:
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        self.easy_settings()

    def easy_settings(self):
        self.ship_speed = 1.5
        self.bullet_speed = 3.0
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10

    def medium_settings(self):
        self.ship_speed = 2.0
        self.bullet_speed = 4.0
        self.alien_speed = 1.5
        self.fleet_drop_speed = 15

    def hard_settings(self):
        self.ship_speed = 3.0
        self.bullet_speed = 5.0
        self.alien_speed = 2.5
        self.fleet_drop_speed = 20

import pygame.font

class Button:
    def __init__(self, ai_game, msg, x, y):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        self.width = 200
        self.height = 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 36)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.centerx = x
        self.rect.centery = y

        self._prep_msg(msg)

    def _prep_msg(self, msg):
        self.msg_image = self.font.render(
            msg, True, self.text_color,
            self.button_color
        )
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        self.screen.fill(
            self.button_color, self.rect
        )
        self.screen.blit(
            self.msg_image, self.msg_image_rect
        )


from button import Button

self.easy_button = Button(self, "Easy", 600, 300)
self.medium_button = Button(self, "Medium", 600, 370)
self.hard_button = Button(self, "Hard", 600, 440)

self.difficulty_selected = False

def _check_difficulty_buttons(self, mouse_pos):
    if self.easy_button.rect.collidepoint(mouse_pos):
        self.settings.easy_settings()
        self.difficulty_selected = True

    elif self.medium_button.rect.collidepoint(mouse_pos):
        self.settings.medium_settings()
        self.difficulty_selected = True

    elif self.hard_button.rect.collidepoint(mouse_pos):
        self.settings.hard_settings()
        self.difficulty_selected = True

    elif event.type == pygame.MOUSEBUTTONDOWN:
    mouse_pos = pygame.mouse.get_pos()
    self._check_difficulty_buttons(mouse_pos)


if not self.stats.game_active:
    self.easy_button.draw_button()
    self.medium_button.draw_button()
    self.hard_button.draw_button()