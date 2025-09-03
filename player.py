import pygame

def draw_player(screen, player):
    
    keyboard_input = pygame.key.get_pressed()
    if keyboard_input[pygame.K_UP]:
        player.y -= 5
    if keyboard_input[pygame.K_DOWN]:
        player.y += 5
    if keyboard_input[pygame.K_LEFT]:
        player.x -= 5
    if keyboard_input[pygame.K_RIGHT]:
        player.x += 5

    pygame.draw.rect(screen, (0, 181, 0), player)