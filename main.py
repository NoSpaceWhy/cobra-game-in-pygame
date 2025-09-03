import pygame
import menu
pygame.init()

# Set up display
screen_width = 800
screen_hight = 600
screen = pygame.display.set_mode((screen_width, screen_hight))
pygame.display.set_caption("Cobra game")

clock = pygame.time.Clock()



while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    screen.fill((0, 0, 0))
    
    menu.menu_start(screen)
    if menu.menu_start(screen) is True:
        print("game is running")
        
    pygame.display.flip()
    clock.tick(60)