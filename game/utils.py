import pygame
import time

# Initialize font module and create a global font object
pygame.font.init()
FONT = pygame.font.SysFont("comicsans", 30)


# -------------------------------------------------
# Draws the complete game frame each loop iteration
# -------------------------------------------------
def draw_window(win, bg, player, raindrops, powerups, start_time, score, lives, shield_timer):
    # Draw background image
    win.blit(bg, (0, 0))

    # Calculate elapsed survival time
    elapsed_time = time.time() - start_time

    # Create HUD text surfaces
    time_text = FONT.render(f"Time: {round(elapsed_time)}s", True, "white")
    score_text = FONT.render(f"Score: {score}", True, "yellow")
    lives_text = FONT.render(f"Lives: {lives}", True, "red")

    # Draw HUD texts on screen
    win.blit(time_text, (10, 10))
    win.blit(score_text, (10, 40))
    win.blit(lives_text, (10, 70))

    # Show shield timer only if shield is active
    if shield_timer > 0:
        shield_text = FONT.render(f"Shield: {round(shield_timer, 1)}s", True, "cyan")
        win.blit(shield_text, (10, 100))

    # Draw player
    player.draw(win)

    # Draw all raindrops
    for drop in raindrops:
        drop.draw(win)

    # Draw all power-ups
    for pu in powerups:
        pu.draw(win)

    # Update the display with everything drawn
    pygame.display.update()

    # Return elapsed time (useful if needed elsewhere)
    return elapsed_time


# -------------------------------------------------
# Displays the Game Over message and pauses briefly
# -------------------------------------------------
def game_over(win, width, height):
    # Render game over text
    lost_text = FONT.render("You Lost!", True, "white")

    # Draw text centered on screen
    win.blit(
        lost_text,
        (width/2 - lost_text.get_width()/2,
         height/2 - lost_text.get_height()/2)
    )

    # Update display to show the message
    pygame.display.update()

    # Pause for 3 seconds before closing
    pygame.time.delay(3000)
