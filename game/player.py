import pygame

# Player dimensions and movement speed
PLAYER_WIDTH, PLAYER_HEIGHT = 80, 100
PLAYER_VEL = 8


# -------------------------------------------------
# Player class handles player sprite, movement,
# and drawing on the screen
# -------------------------------------------------
class Player:
    def __init__(self, x, y):
        # Load and scale the player image
        self.image = pygame.transform.scale(
            pygame.image.load("assets/player.png"),
            (PLAYER_WIDTH, PLAYER_HEIGHT)
        )

        # Create a rectangle for position and collision detection
        self.rect = self.image.get_rect(topleft=(x, y))

    # ---------------------------------------------
    # Handle left/right movement based on key input
    # ---------------------------------------------
    def move(self, keys, screen_width):
        # Move left if LEFT key is pressed and player is inside screen
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= PLAYER_VEL

        # Move right if RIGHT key is pressed and player is inside screen
        if keys[pygame.K_RIGHT] and self.rect.right < screen_width:
            self.rect.x += PLAYER_VEL

    # ---------------------------------------------
    # Draw the player on the game window
    # ---------------------------------------------
    def draw(self, win):
        win.blit(self.image, (self.rect.x, self.rect.y))
