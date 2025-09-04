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
        
    
    # collision of the apple
        
    pygame.draw.rect(screen, player_color, player_rect)
    # return game_over_state

# apple 
og_change_pos = 0
change_pos = 1

apple_pos = [100,100]
apple_counter = 0

def apple():
    
    apple_rect = pygame.Rect(apple_pos[0], apple_pos[1], 30, 30)
    apple_color = (255, 0, 0)
    
    if apple_rect.colliderect(player_rect):
        apple_position()
        global apple_counter
        apple_counter += 1
    
    pygame.draw.rect(screen, apple_color, apple_rect)
    
def apple_position():
    apple_pos[0] = random.randint(0, screen_width - 30)
    apple_pos[1] = random.randint(0, screen_hight - 30)
    return apple_pos

def apple_pointer():
    font_apple = pygame.font.SysFont(None, 35)
    apple_text = font_apple.render(f"Apple: {apple_counter}", True, (255, 255, 255))
    screen.blit(apple_text, (10, 10))

# game states
def game_over():
    game_over_text = font.render("Game Over", True, (255, 0, 0))
    game_over_text_rect = game_over_text.get_rect(center=(screen_width/2, screen_hight/2))
    screen.blit(game_over_text, game_over_text_rect)

def game():
    apple()
    player_func()
    apple_pointer()
    if game_over_state:
        game_over()
    else:
        player_func()
        
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    screen.fill((0, 0, 0))
    
    game()
    
    pygame.display.flip()
    clock.tick(60)   