import pygame
import random
import os

# --- Constants for the Game Window ---
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
PIXEL_SIZE = 10

# --- Colors ---
BLACK = (0, 0, 0)
GREEN = (50, 205, 50)
RED = (255, 69, 0)

try:
    # --- Initialize Pygame ---
    pygame.init()
    pygame.font.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pixel Frog Hopper")
    clock = pygame.time.Clock()

    # --- Font Properties ---
    # Attempt to use the default font, or fall back to a common system font.
    try:
        font = pygame.font.Font(None, 36)
    except Exception:
        if os.name == 'posix':
            font = pygame.font.SysFont("dejavusansmono", 36)
        else:
            font = pygame.font.SysFont("arial", 36)

    # --- Frog Properties ---
    frog_size = (PIXEL_SIZE * 3, PIXEL_SIZE * 3)
    frog_rect = pygame.Rect(
        SCREEN_WIDTH // 2,
        SCREEN_HEIGHT - (PIXEL_SIZE * 5),
        frog_size[0],
        frog_size[1]
    )
    frog_y_velocity = 0
    gravity = 0.5
    is_on_ground = True

    # --- Bug Properties ---
    bug_size = (PIXEL_SIZE, PIXEL_SIZE)
    bugs = []
    score = 0

    def spawn_bug():
        """Spawns a new bug at a random location on the screen."""
        bug_x = random.randint(0, SCREEN_WIDTH - bug_size[0])
        bug_y = random.randint(0, SCREEN_HEIGHT // 2)
        bugs.append(pygame.Rect(bug_x, bug_y, bug_size[0], bug_size[1]))

    for _ in range(10):
        spawn_bug()

    # --- Game Loop ---
    running = True
    while running:
        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and is_on_ground:
                    frog_y_velocity = -12
                    is_on_ground = False

        # --- Game Logic ---
        frog_y_velocity += gravity
        frog_rect.y += frog_y_velocity

        if frog_rect.y >= SCREEN_HEIGHT - frog_size[1]:
            frog_rect.y = SCREEN_HEIGHT - frog_size[1]
            frog_y_velocity = 0
            is_on_ground = True

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            frog_rect.x -= 5
        if keys[pygame.K_RIGHT]:
            frog_rect.x += 5

        frog_rect.x = max(0, min(frog_rect.x, SCREEN_WIDTH - frog_size[0]))

        # --- Collision Detection ---
        for bug in bugs[:]:
            if frog_rect.colliderect(bug):
                bugs.remove(bug)
                score += 1
                spawn_bug()

        # --- Drawing ---
        screen.fill(BLACK)
        pygame.draw.rect(screen, GREEN, frog_rect)
        for bug in bugs:
            pygame.draw.rect(screen, RED, bug)

        score_text = font.render(f"Score: {score}", True, GREEN)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

        # --- Frame Rate ---
        clock.tick(60)

except ImportError:
    # This error handler will only trigger if Pygame isn't installed.
    print("\n-----------------------------------------------------")
    print("Error: The 'pygame' library was not found.")
    print("Please install it using the command: pip install pygame")
    print("-----------------------------------------------------")
finally:
    # --- Quit Pygame ---
    pygame.quit()
