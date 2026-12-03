#import pygame

class Settings:
    """ A class to store all settings"""

    def __init__(self):
        """ Initialze the game's settings"""
        # Set width of screen
        self.screen_width = 1200
        self.screen_height = 600
        self.bg_color = ((0,0,0))

    
        # Settings for Link
        self.link_speed = 15
        self.gravity = 1
        self.jump_velocity = 16  # Initial upward velocity
        self.pixel_offset = 25

        # Dash properties
        self.is_dashing = False
        self.dash_duration = 10  # Dash lasts 10 frames
        self.dash_timer = 0
        self.dash_speed = 20  # Speed during dash
        self.dash_cooldown = 1  # Cooldown time before next dash
        self.cooldown_timer = 0

        self.collectible_spawn_time = 500

        # Parallax scrolling speeds
        self.layer1_speed = 1  # clouds
        self.layer2_speed = 3  # back trees
        self.layer3_speed = 5  # small trees
        self.layer4_speed = 12  # Fground

        self.main_music = 'zelda/media/zelda.mp3'
        self.collect_sound = 'zelda/media/collect.wav'
        self.jump_sound = 'zelda/media/link_jump.wav'
        self.collectible = 'zelda/media/heart.png'
        self.link_image = 'zelda/media/link.png'
        
        



        