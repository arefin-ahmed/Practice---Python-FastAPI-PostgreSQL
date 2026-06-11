import pygame
import sys

pygame.init()

# Screen settings
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Minecraft")

# Colors
SKY = (135, 206, 235)
GRASS = (34, 177, 76)
DIRT = (120, 72, 0)

# Block settings
BLOCK_SIZE = 40

# Create world
world = {}

for x in range(25):
    for y in range(12, 18):
        world[(x, y)] = "grass" if y == 12 else "dirt"

player_x = 300
player_y = 200
speed = 5

clock = pygame.time.Clock()

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Place block
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            block_x = mx // BLOCK_SIZE
            block_y = my // BLOCK_SIZE

            if event.button == 1:  # Left click
                world[(block_x, block_y)] = "grass"

            if event.button == 3:  # Right click
                world.pop((block_x, block_y), None)

    # Movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
        player_x -= speed

    if keys[pygame.K_d]:
        player_x += speed

    if keys[pygame.K_w]:
        player_y -= speed

    if keys[pygame.K_s]:
        player_y += speed

    # Draw
    screen.fill(SKY)

    for (x, y), block_type in world.items():

        color = GRASS if block_type == "grass" else DIRT

        pygame.draw.rect(
            screen,
            color,
            (
                x * BLOCK_SIZE,
                y * BLOCK_SIZE,
                BLOCK_SIZE,
                BLOCK_SIZE
            )
        )

        pygame.draw.rect(
            screen,
            (0, 0, 0),
            (
                x * BLOCK_SIZE,
                y * BLOCK_SIZE,
                BLOCK_SIZE,
                BLOCK_SIZE
            ),
            1
        )

    # Player
    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (player_x, player_y, 30, 50)
    )

    pygame.display.flip()

pygame.quit()
sys.exit()