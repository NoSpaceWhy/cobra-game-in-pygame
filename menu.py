import pygame

def start_text(screen, size, text, x_cords, y_cords):
    font = pygame.font.Font(None, size)
    start_text = font.render(text, True, (255, 255, 255))
    start_rect = start_text.get_rect(x=x_cords,y=y_cords)
    screen.blit(start_text, start_rect)

def menu_start(screen):
    screen.fill((0, 0, 0))
    start_text(screen, 80, "Cobra Game", 200,100)
    start_text(screen, 75, "Press SPACE to start", 100,200)
    if pygame.key.get_pressed()[pygame.K_SPACE]:
        print("Game Started") 
        return True
