import pygame
import random

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FROG_SIZE = 30
BUG_SIZE = 10
HOP_HEIGHT = 50
HOP_DURATION = 150 # milliseconds

# --- Colors ---
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# --- Initialize Pygame ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Hopping Frog")
clock = pygame.time.Clock()

# --- Score ---
score = 0
font = pygame.font.SysFont(None, 36)

# --- Frog Sprite (a simple green rectangle) ---
frog_x = SCREEN_WIDTH // 2
frog_y = SCREEN_HEIGHT - FROG_SIZE * 2
frog_rect = pygame.Rect(frog_x, frog_y, FROG_SIZE, FROG_SIZE)
is_hopping = False
hop_start_time = 0

# --- Bugs ---
bugs = []
def spawn_bug():
    bug_x = random.randint(0, SCREEN_WIDTH - BUG_SIZE)
    bug_y = random.randint(0, SCREEN_HEIGHT // 2)
    bugs.append(pygame.Rect(bug_x, bug_y, BUG_SIZE, BUG_SIZE))

for _ in range(10): # Spawn 10 initial bugs
    spawn_bug()

# --- Game Loop ---
running = True
while running:
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not is_hopping:
                is_hopping = True
                hop_start_time = pygame.time.get_ticks()

    # --- Frog Movement ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        frog_x -= 5
    if keys[pygame.K_RIGHT]:
        frog_x += 5

    # Keep frog within screen bounds
    frog_x = max(0, min(frog_x, SCREEN_WIDTH - FROG_SIZE))

    # --- Frog Hop Animation Logic ---
    if is_hopping:
        current_time = pygame.time.get_ticks()
        elapsed_time = current_time - hop_start_time

        if elapsed_time < HOP_DURATION:
            # Ascending part of the hop
            hop_progress = elapsed_time / HOP_DURATION
            frog_y = (SCREEN_HEIGHT - FROG_SIZE * 2) - (HOP_HEIGHT * (1 - (2 * hop_progress - 1)**2))
        else:
            # End of hop
            is_hopping = False
            frog_y = SCREEN_HEIGHT - FROG_SIZE * 2

    # Update frog position
    frog_rect.x = frog_x
    frog_rect.y = frog_y

    # --- Collision Detection & Score ---
    for bug in bugs[:]:  # Iterate over a copy to safely remove items
        if frog_rect.colliderect(bug):
            bugs.remove(bug)
            score += 10 # Increase score
            spawn_bug() # Spawn a new bug to replace the eaten one

    # --- Drawing ---
    screen.fill(BLACK)  # Clear screen with black

    # Draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.draw.rect(screen, GREEN, frog_rect) # Draw the frog

    for bug in bugs:
        pygame.draw.rect(screen, RED, bug) # Draw the bugs

    pygame.display.flip()  # Update the display

    # --- Frame Rate ---
    clock.tick(60) # Limits the game to 60 frames per second

# --- Quit Pygame ---
pygame.quit()
