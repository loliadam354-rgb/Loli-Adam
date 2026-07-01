import pygame
import sys
import random

pygame.init()

# Fenêtre
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Beach Buggy Racing")

# Couleurs
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)

# Position de la voiture
car_x, car_y = WIDTH // 2, HEIGHT - 120
car_speed = 7

# Obstacles
obstacle_width, obstacle_height = 50, 100
obstacle_x = random.randint(100, WIDTH - 100)
obstacle_y = -obstacle_height
obstacle_speed = 16

# Score
score = 0
font = pygame.font.SysFont(None, 40)

clock = pygame.time.Clock()

def draw_car(x, y):
    pygame.draw.rect(screen, RED, (x, y, 60, 100))

def draw_obstacle(x, y):
    pygame.draw.rect(screen, GREEN, (x, y, obstacle_width, obstacle_height))

def show_score(points):
    text = font.render("Score: " + str(points), True, BLACK)
    screen.blit(text, (10, 10))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > 0:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < WIDTH - 50:
        car_x += car_speed

    # Déplacer obstacle
    obstacle_y += obstacle_speed
    if obstacle_y > HEIGHT:
        obstacle_y = -obstacle_height
        obstacle_x = random.randint(100, WIDTH - 100)
        score += 1  # +1 point quand on évite un obstacle

    # Collision
    if (car_y < obstacle_y + obstacle_height and
        car_y + 100 > obstacle_y and
        car_x < obstacle_x + obstacle_width and
        car_x + 50 > obstacle_x):
        print("💥 Crash! Score final:", score)
        pygame.quit()
        sys.exit()

    # Dessin
    screen.fill(WHITE)
    draw_car(car_x, car_y)
    draw_obstacle(obstacle_x, obstacle_y)
    show_score(score)

    pygame.display.flip()
    clock.tick(100)
