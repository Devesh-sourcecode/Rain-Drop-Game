import pygame
import time
import random

# Import game components from local package
from .player import Player
from .raindrop import Raindrop
from .powerup import PowerUp
from .utils import draw_window, game_over
from .menu import main_menu


# -------------------------------------------------
# Draws the semi-transparent pause screen overlay
# and returns clickable button rectangles
# -------------------------------------------------
def draw_pause_overlay(win, width, height):
    # Create dark transparent overlay
    overlay = pygame.Surface((width, height))
    overlay.fill((0, 0, 0))
    overlay.set_alpha(180)
    win.blit(overlay, (0, 0))

    # Draw pause title
    font = pygame.font.Font(None, 74)
    text = font.render("PAUSED", True, (255, 255, 255))
    win.blit(text, (width//2 - text.get_width()//2, height//2 - 180))

    # Create pause menu buttons
    small_font = pygame.font.Font(None, 50)
    buttons = {
        "resume": pygame.Rect(width//2 - 100, height//2 - 60, 200, 60),
        "restart": pygame.Rect(width//2 - 100, height//2 + 20, 200, 60),
        "quit": pygame.Rect(width//2 - 100, height//2 + 100, 200, 60),
    }

    # Draw buttons and labels
    for name, rect in buttons.items():
        pygame.draw.rect(win, (60, 60, 60), rect, border_radius=10)
        label = small_font.render(name.upper(), True, (255, 255, 255))
        win.blit(
            label,
            (rect.centerx - label.get_width()//2,
             rect.centery - label.get_height()//2)
        )

    # Update display so pause screen becomes visible
    pygame.display.update()
    return buttons


# -------------------------------------------------
# Resets all game variables to initial state
# -------------------------------------------------
def reset_game():
    player = Player(450, 650)  # Create player at starting position
    raindrops = []
    powerups = []
    lives = 3
    score = 0
    drop_velocity = 4
    shield_timer = 0
    start_time = time.time()
    return player, raindrops, powerups, lives, score, drop_velocity, shield_timer, start_time


# -------------------------------------------------
# Main game loop
# -------------------------------------------------
def run():
    # Initialize pygame systems
    pygame.init()
    pygame.mixer.init()

    WIDTH, HEIGHT = 1000, 800
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Rain Drops Game")

    # 🎵 Load and play background music (loop forever)
    pygame.mixer.music.load("assets/bg-music.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

    # Load sound effects
    hit_sound = pygame.mixer.Sound("assets/hit.wav")
    power_sound = pygame.mixer.Sound("assets/powerup.mp3")

    # Load and scale background image
    BG = pygame.transform.scale(
        pygame.image.load("assets/bg-image.png"), (WIDTH, HEIGHT)
    )

    clock = pygame.time.Clock()

    # Show main menu before starting the game
    menu_action = main_menu(WIN, WIDTH, HEIGHT)
    if menu_action == "quit":
        pygame.quit()
        return

    # Initialize game state
    player, raindrops, powerups, lives, score, drop_velocity, shield_timer, start_time = reset_game()

    powerup_spawn_timer = 0
    raindrop_spawn_timer = 0
    running = True
    paused = False
    buttons = {}  # Stores pause menu buttons

    # ================= MAIN LOOP =================
    while running:
        dt = clock.tick(60)  # Limit to 60 FPS and get delta time
        elapsed_time = time.time() - start_time

        # -------- Event Handling --------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Toggle pause with P key
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                paused = not paused

            # Handle pause menu mouse clicks
            elif paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse = pygame.mouse.get_pos()
                if buttons and buttons["resume"].collidepoint(mouse):
                    paused = False
                elif buttons and buttons["restart"].collidepoint(mouse):
                    # Reset game state
                    player, raindrops, powerups, lives, score, drop_velocity, shield_timer, start_time = reset_game()
                    paused = False
                elif buttons and buttons["quit"].collidepoint(mouse):
                    running = False

        # -------- Pause Mode --------
        if paused:
            # Draw current frame behind pause overlay
            draw_window(
                WIN, BG, player, raindrops, powerups,
                start_time, score, lives, shield_timer
            )

            # Draw pause menu
            buttons = draw_pause_overlay(WIN, WIDTH, HEIGHT)

            # Reduce CPU usage while paused
            clock.tick(10)
            continue

        # -------- Player Movement --------
        keys = pygame.key.get_pressed()
        player.move(keys, WIDTH)

        # -------- Spawn Raindrops --------
        raindrop_spawn_timer += dt
        if raindrop_spawn_timer > 800:
            raindrops.append(Raindrop(WIDTH, drop_velocity))
            raindrop_spawn_timer = 0

        # -------- Spawn PowerUps --------
        powerup_spawn_timer += dt
        if powerup_spawn_timer > 7000:
            powerups.append(PowerUp(WIDTH))
            powerup_spawn_timer = 0

        # -------- Raindrop Collision --------
        for drop in raindrops[:]:
            drop.move()

            # If raindrop leaves screen → increase score
            if drop.off_screen(HEIGHT):
                raindrops.remove(drop)
                score += 1

            # If raindrop hits player
            elif drop.rect.colliderect(player.rect):
                hit_sound.play()
                if shield_timer <= 0:
                    lives -= 1
                raindrops.remove(drop)

                # Game over check
                if lives <= 0:
                    game_over(WIN, WIDTH, HEIGHT)
                    running = False

        # -------- PowerUp Collision --------
        for pu in powerups[:]:
            pu.move()

            if pu.off_screen(HEIGHT):
                powerups.remove(pu)

            elif pu.rect.colliderect(player.rect):
                power_sound.play()

                # Apply power-up effect
                if pu.type == "life":
                    lives = min(5, lives + 1)  # Max lives = 5
                elif pu.type == "shield":
                    shield_timer = 6
                elif pu.type == "slow":
                    drop_velocity = max(2, drop_velocity - 1)

                powerups.remove(pu)

        # -------- Shield Timer --------
        if shield_timer > 0:
            shield_timer -= dt / 1000

        # -------- Difficulty Scaling --------
        if int(elapsed_time) % 15 == 0 and drop_velocity < 12:
            drop_velocity = 4 + int(elapsed_time) // 15

        # -------- Draw Frame --------
        draw_window(
            WIN, BG, player, raindrops, powerups,
            start_time, score, lives, shield_timer
        )

    # Quit pygame safely
    pygame.quit()
