# all time high score

import sys
import pygame


class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()

        try:
            with open("high_score.txt") as file:
                self.high_score = int(file.read())
        except (FileNotFoundError, ValueError):
            self.high_score = 0

    def reset_stats(self):
        """Initialize statistics that can change."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def update_high_score(self):
        """Update the high score if the current score is higher."""
        if self.score > self.high_score:
            self.high_score = self.score
            with open("high_score.txt", "w") as file:
                file.write(str(self.high_score))

        if event.type == pygame.QUIT:
            with open("high_score.txt", "w") as file:
                file.write(str(self.stats.high_score))


        if event.type == pygame.QUIT:
            with open("high_score.txt", "w") as file:
               file.write(str(self.stats.high_score))

    sys.exit()          