import pygame
import math
import sys
pygame.init()
# Screen setup
screen = pygame.display.set_mode((600, 300))
pygame.display.set_caption("Elliptical Orbit")

clock = pygame.time.Clock()

xRadius = 250
yRadius = 100  # Ellipse vertical radius

degree = 0  # Starting angle

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    # Calculate planet position
    x1 = int(math.cos(math.radians(degree)) * xRadius) + 300
    y1 = int(math.sin(math.radians(degree)) * yRadius) + 150
    # Draw background and orbit
    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 0, 0), [300, 150], 35)          # Sun
    pygame.draw.ellipse(screen, (255, 255, 255), [50, 50, 500, 200], 1)  # Orbit path
    pygame.draw.circle(screen, (0, 0, 255), [x1, y1], 15)            # Blue planet
    pygame.display.flip()
    # Increment degree for animation
    degree = (degree + 3) % 360
    # Control speed (frames per second)
    clock.tick(30)
