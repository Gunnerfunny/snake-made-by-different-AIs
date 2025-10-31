import pygame

# Initialize pygame
pygame.init()

# Set the screen dimensions
screen_width = 640
screen_height = 480
screen = pygame.display.set_mode((screen_width, screen_height))

# Set the title of the window
pygame.display.set_caption("Snake Game")

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Define game variables
snake_speed = 10 # Speed of the snake in pixels per frame
snake_length = 5 # Length of the snake in pixels
food_x = screen_width // 2
food_y = screen_height // 2
score = 0

# Define functions
def draw_grid():
    for x in range(0, screen_width, 10):
        pygame.draw.line(screen, BLACK, (x, 0), (x, screen_height))
    for y in range(0, screen_height, 10):
        pygame.draw.line(screen, BLACK, (0, y), (screen_width, y))

def draw_snake():
    for x in range(food_x - snake_length, food_x + snake_length + 1):
        for y in range(food_y - snake_length, food_y + snake_length + 1):
            pygame.draw.rect(screen, GREEN, (x, y, 10, 10))

def draw_food():
    pygame.draw.circle(screen, RED, (food_x, food_y), 5)

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    # Move the snake
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        food_x -= snake_speed
    elif keys[pygame.K_RIGHT]:
        food_x += snake_speed
    elif keys[pygame.K_UP]:
        food_y -= snake_speed
    elif keys[pygame.K_DOWN]:
        food_y += snake_speed

    # Collision detection
    if food_x < 0 or food_x > screen_width - 10:
        score += 1
        food_x = random.randint(0, screen_width - 10)
    elif food_y < 0 or food_y > screen_height - 10:
        score += 1
        food_y = random.randint(0, screen_height - 10)

    # Draw the game elements
    draw_grid()
    draw_snake()
    draw_food()

    # Update the window
    pygame.display.update()