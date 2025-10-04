import pygame
import random
pygame.init()
WIDTH, HEIGHT = 500, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("basic game")
player_size = 50
x, y = WIDTH//2, HEIGHT//2
speed = 5
coin_size = 30
coin_x = random.randint(0, WIDTH-coin_size)
coin_y = random.randint(0, HEIGHT-coin_size)
clock = pygame.time.Clock()
score = 0
font = pygame.font.SysFont("Arial", 24)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and x < WIDTH - player_size:
        x += speed
    if keys[pygame.K_LEFT] and x > 0:
        x -= speed
    if keys[pygame.K_DOWN] and y < HEIGHT - player_size:
        y += speed
    if keys[pygame.K_UP] and y > 0:
        y -= speed
    player_rect = pygame.Rect(x, y, player_size, player_size)
    coin_rect = pygame.Rect(coin_x, coin_y, coin_size, coin_size)
    if player_rect.colliderect(coin_rect):
        score += 1
        coin_x = random.randint(0, WIDTH-coin_size)
        coin_y = random.randint(0, HEIGHT-coin_size)
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 0, 0), player_rect)
    pygame.draw.rect(screen, (255, 222, 0), coin_rect)
    score_text = font.render(f"Score: {score}", True, (255, 222, 222))
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()