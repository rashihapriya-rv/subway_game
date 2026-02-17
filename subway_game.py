import pygame
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Subway Surfer Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Lanes
lanes = [100, 180, 260]
lane_index = 1

# Player
player = pygame.Rect(lanes[lane_index], 500, 40, 60)
velocity_y = 0
is_jump = False

# Obstacle
obstacle = pygame.Rect(random.choice(lanes), -60, 40, 60)

score = 0
speed = 6

running = True
while running:
    screen.fill((50, 50, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Move left
    if keys[pygame.K_LEFT] and lane_index > 0:
        lane_index -= 1
        pygame.time.delay(150)

    # Move right
    if keys[pygame.K_RIGHT] and lane_index < 2:
        lane_index += 1
        pygame.time.delay(150)

    # Jump
    if keys[pygame.K_UP] and not is_jump:
        is_jump = True
        velocity_y = -15

    # Jump physics
    if is_jump:
        player.y += velocity_y
        velocity_y += 1
        if player.y >= 500:
            player.y = 500
            is_jump = False

    player.x = lanes[lane_index]

    # Obstacle movement
    obstacle.y += speed

    if obstacle.y > HEIGHT:
        obstacle.y = -60
        obstacle.x = random.choice(lanes)
        score += 1
        speed += 0.3

    # Collision
    if player.colliderect(obstacle):
        print("GAME OVER")
        running = False

    # Draw player & obstacle
    pygame.draw.rect(screen, (0, 255, 0), player)
    pygame.draw.rect(screen, (255, 0, 0), obstacle)

    # Score display
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
