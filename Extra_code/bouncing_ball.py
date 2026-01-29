import sys, pygame
pygame.init()
# Screen setup
size = width, height = 800, 400
speed = [1, 1]
background = (255, 255, 255)  # White background

screen = pygame.display.set_mode(size)
pygame.display.set_caption("Bouncing Ball")
# Load image (make sure 'images.jpg' exists in the same folder)
try:
    ball = pygame.image.load("images.jpg")
except pygame.error:
    print("⚠️  Error: Could not load 'images.jpg'. Make sure it's in the same folder.")
    sys.exit()

ballrect = ball.get_rect()
# Game loop
while True:
    # Handle quit events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    # Move the ball
    ballrect = ballrect.move(speed)
    # Bounce off the walls
    if ballrect.left < 0 or ballrect.right > width:
        speed[0] = -speed[0]
    if ballrect.top < 0 or ballrect.bottom > height:
        speed[1] = -speed[1]
    # Draw everything
    screen.fill(background)
    screen.blit(ball, ballrect)
    pygame.display.flip()
