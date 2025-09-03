import pygame
import player

def game_start(screen):
    screen.fill((0, 0, 0))
    # Game logic and rendering will go here
    player.draw_player(screen)
    