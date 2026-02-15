import pygame
import random

# Size and falling speed of power-up items
POWERUP_SIZE = 40
POWERUP_VEL = 3


# -------------------------------------------------
# PowerUp class handles different bonus items
# (life, shield, slow)
# -------------------------------------------------
class PowerUp:
    # Available power-up types
    TYPES = ["life", "shield", "slow"]

    # Corresponding icon paths for each power-up
    ICONS = {
        "life": "assets/life.png",
        "shield": "assets/shield.png",
        "slow": "assets/slow.png"
    }

    def __init__(self, screen_width):
        # Randomly choose the type of power-up
        self.type = random.choice(self.TYPES)

        # Create rectangle positioned randomly at the top
        self.rect = pygame.Rect(
            random.randint(0, screen_width - POWERUP_SIZE),
            -POWERUP_SIZE,
            POWERUP_SIZE,
            POWERUP_SIZE,
        )

        # Load and scale the corresponding icon
        self.icon = pygame.transform.scale(
            pygame.image.load(self.ICONS[self.type]),
            (POWERUP_SIZE, POWERUP_SIZE)
        )

    # ---------------------------------------------
    # Move the power-up downward each frame
    # ---------------------------------------------
    def move(self):
        self.rect.y += POWERUP_VEL

    # ---------------------------------------------
    # Check if power-up has moved off the screen
    # ---------------------------------------------
    def off_screen(self, screen_height):
        return self.rect.y > screen_height

    # ---------------------------------------------
    # Draw the power-up icon on the window
    # ---------------------------------------------
    def draw(self, win):
        win.blit(self.icon, (self.rect.x, self.rect.y))
