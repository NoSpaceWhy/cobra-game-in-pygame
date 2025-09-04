import pygame
import random
pygame.init()


# Set up display
screen_width = 800
screen_hight = 600
screen = pygame.display.set_mode((screen_width, screen_hight))
pygame.display.set_caption("Cobra game")
clock = pygame.time.Clock()

# game states
game_over_state = False

# font
font = pygame.font.SysFont(None, 55)

# player stuff
player_pos = [100, 50]
player_color = (0, 255, 0)
player_speed = 5
player_rect = pygame.Rect(player_pos[0], player_pos[1], 50, 50)

def player_func():
    global game_over_state
    game_over_state = False
    
    player_rect.topleft = player_pos

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN]:
        player_pos[1] += player_speed        
    
    # bounders
    if player_pos[0] < 0:
        game_over_state = True
        player_pos[0] = 0
        return game_over_state
        
    if player_pos[0] > screen_width - player_rect.width + 1:
        game_over_state = True
        player_pos[0] = screen_width - player_rect.width
        return game_over_state
        
    if player_pos[1] < 0:
        game_over_state = True
        player_pos[1] = 0
        return game_over_state
        
    if player_pos[1] > screen_hight - player_rect.height + 1:
        game_over_state = True
        player_pos[1] = screen_hight - player_rect.height
        return game_over_state
        
    pygame.draw.rect(screen, player_color, player_rect)
    return game_over_state

def player_increase():
    player_rect.width += 5
    player_rect.height += 5

# apple 
og_change_pos = 0
change_pos = 1

apple_pos = [100,100]
global apple_counter
apple_counter = 0

def apple():
    
    apple_rect = pygame.Rect(apple_pos[0], apple_pos[1], 30, 30)
    apple_color = (255, 0, 0)
    
    if apple_rect.colliderect(player_rect):
        apple_position()
        global apple_counter
        apple_counter += 1
        player_increase()
    
    pygame.draw.rect(screen, apple_color, apple_rect)
    
def apple_position():
    apple_pos[0] = random.randint(0, screen_width - 30)
    apple_pos[1] = random.randint(0, screen_hight - 30)
    return apple_pos

def apple_pointer(x_cords,y_cords):
    font_apple = pygame.font.SysFont(None, 35)
    apple_text = font_apple.render(f"Apple: {apple_counter}", True, (255, 255, 255))
    apple_text_rect = apple_text.get_rect()
    apple_text_rect.topleft = (x_cords, y_cords)
    screen.blit(apple_text, apple_text_rect)

# game states
def game_over():
    global game_over_state
    if game_over_state:
        game_over_text = font.render("Game Over", True, (255, 0, 0))
        game_over_text_rect = game_over_text.get_rect(center=(screen_width/2, screen_hight/2))
        
        continue_text = font.render("Press any key to continue", True, (255, 255, 255))
        continue_text_rect = continue_text.get_rect(center=(screen_width/2, screen_hight/2 + 50))
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    game_over_state = False
                    player_pos[0] = 100
                    player_pos[1] = 50
                    player_rect.width = 50
                    player_rect.height = 50
                    apple_position()
                    apple_counter = 0
                    return
            screen.fill((0, 0, 0))
            screen.blit(game_over_text, game_over_text_rect)
            screen.blit(continue_text, continue_text_rect)
            apple_pointer(300,400)
            pygame.display.flip()

def game():
    apple()
    player_func()
    apple_pointer(10,10)
    game_over()
    
def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        
        screen.fill((0, 0, 0))
        if game_over_state:
            game_over()
        else:
            game()
        
        
        pygame.display.flip()
        clock.tick(60)
main()