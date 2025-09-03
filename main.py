import pygame
import menu
import game
pygame.init()

# Set up display
screen_width = 800
screen_hight = 600
screen = pygame.display.set_mode((screen_width, screen_hight))
pygame.display.set_caption("Cobra game")

clock = pygame.time.Clock()

# menu loop
is_menu = True

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    screen.fill((0, 0, 0))
    
    if is_menu:
        menu_result = menu.menu_start(screen)
        if menu_result:
            is_menu = False
    else:
        game.game_start(screen)
    
    pygame.display.flip()
    clock.tick(60)