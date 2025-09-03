import pygame
import player

def game_start(screen):
    screen.fill((0, 0, 0))
    # player 
    player = pygame.Rect(375, 275, 50, 50)
    
    
    # Game logic and rendering will go here
    player.draw_player(screen, player)
    
    