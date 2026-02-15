import pygame
import random

# Dimensions of each raindrop
RAINDROP_WIDTH, RAINDROP_HEIGHT = 10, 30


# -------------------------------------------------
# Raindrop class handles falling obstacles
# -------------------------------------------------
class Raindrop:
    def __init__(self, screen_width, velocity):
        # Create raindrop rectangle at random x position above screen
        self.rect = pygame.Rect(
            random.randint(0, screen_width - RAINDROP_WIDTH),
            -RAINDROP_HEIGHT,  # Start just above the visible screen
            RAINDROP_WIDTH,
            RAINDROP_HEIGHT,
        )

        # Falling speed of this raindrop
        self.vel = velocity

        # Color used to draw the raindrop
        self.color = (0, 150, 255)

    # ---------------------------------------------
    # Move raindrop downward each frame
    # ---------------------------------------------
    def move(self):
        self.rect.y += self.vel

    # ---------------------------------------------
    # Check if raindrop has left the screen
    # ---------------------------------------------
    def off_screen(self, screen_height):
        return self.rect.y > screen_height

    # ---------------------------------------------
    # Draw the raindrop on the game window
    # ---------------------------------------------
    def draw(self, win):
        pygame.draw.rect(win, self.color, self.rect)
