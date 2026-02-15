import pygame

# -------------------------------------------------
# Helper function to draw text centered horizontally
# -------------------------------------------------
def draw_text_centered(win, text, font, color, y):
    # Render the text surface
    label = font.render(text, True, color)
    # Draw text centered on the window width at given y position
    win.blit(label, (win.get_width()//2 - label.get_width()//2, y))


# -------------------------------------------------
# Main menu screen (Play / Instructions / Quit)
# -------------------------------------------------
def main_menu(win, width, height):
    pygame.font.init()

    # Fonts for title and buttons
    title_font = pygame.font.Font(None, 100)
    button_font = pygame.font.Font(None, 55)

    clock = pygame.time.Clock()

    # Background color of menu
    bg_color = (15, 15, 25)

    # Button dimensions
    BUTTON_WIDTH = 420
    BUTTON_HEIGHT = 70

    # Create button rectangles (centered)
    buttons = {
        "play": pygame.Rect(width//2 - BUTTON_WIDTH//2, height//2 - 60, BUTTON_WIDTH, BUTTON_HEIGHT),
        "instructions": pygame.Rect(width//2 - BUTTON_WIDTH//2, height//2 + 40, BUTTON_WIDTH, BUTTON_HEIGHT),
        "quit": pygame.Rect(width//2 - BUTTON_WIDTH//2, height//2 + 140, BUTTON_WIDTH, BUTTON_HEIGHT),
    }

    running = True
    show_instructions = False  # Controls whether instructions screen is shown

    # ================= MENU LOOP =================
    while running:
        clock.tick(60)  # Limit menu to 60 FPS
        win.fill(bg_color)

        # Get current mouse position for hover effects
        mouse_pos = pygame.mouse.get_pos()

        # -------- Main Menu Screen --------
        if not show_instructions:
            # Draw game title
            draw_text_centered(win, "RAIN DROPS", title_font, (0, 200, 255), 180)

            # Draw each button
            for name, rect in buttons.items():
                # Change color on hover
                color = (70, 70, 100) if rect.collidepoint(mouse_pos) else (40, 40, 60)
                pygame.draw.rect(win, color, rect, border_radius=10)

                # Draw button label centered inside button
                label = button_font.render(name.upper(), True, (255, 255, 255))
                win.blit(
                    label,
                    (rect.centerx - label.get_width()//2,
                     rect.centery - label.get_height()//2)
                )

        # -------- Instructions Screen --------
        else:
            # Draw instructions title
            draw_text_centered(win, "INSTRUCTIONS", title_font, (255, 255, 255), 150)

            small_font = pygame.font.Font(None, 40)

            # Instruction text lines
            lines = [
                "<- / -> : Move player",
                "P : Pause / Resume",
                "Catch powerups, avoid raindrops",
                "Collect lives & shields to survive longer",
                "",
                "Press ESC to go back"
            ]

            # Starting position and spacing between lines
            start_y = 300
            line_gap = 40

            # Render each instruction line centered
            for i, line in enumerate(lines):
                text_surface = small_font.render(line, True, (200, 200, 200))
                text_rect = text_surface.get_rect(center=(width//2, start_y + i*line_gap))
                win.blit(text_surface, text_rect)

        # Update the display each frame
        pygame.display.update()

        # -------- Event Handling --------
        for event in pygame.event.get():
            # Window close button
            if event.type == pygame.QUIT:
                return "quit"

            # ESC key to go back from instructions screen
            if event.type == pygame.KEYDOWN and show_instructions:
                if event.key == pygame.K_ESCAPE:
                    show_instructions = False

            # Mouse click handling for buttons
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not show_instructions:
                if buttons["play"].collidepoint(mouse_pos):
                    return "play"
                elif buttons["instructions"].collidepoint(mouse_pos):
                    show_instructions = True
                elif buttons["quit"].collidepoint(mouse_pos):
                    return "quit"
