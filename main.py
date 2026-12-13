import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame
import messages
import scores
import texts

def convert_png_to_surface(png_path):
    """
    Load a PNG file as a Pygame surface.
    """
    return pygame.image.load(png_path)

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
pygame.init()

screen_info = pygame.display.Info()
SCREEN_WIDTH, SCREEN_HEIGHT = screen_info.current_w // 1.2, screen_info.current_h // 1.2
width_unit = SCREEN_WIDTH / 1500
height_unit = SCREEN_HEIGHT / 1500

screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Typhoon")
color_background = (0, 0, 0)

script_dir = os.path.dirname(os.path.abspath(__file__))
svg_logo_path = os.path.join(script_dir, 'typhoon_logo.svg')
window_icon_path = os.path.join(script_dir, 'typhoon_icon.png')
screen_logo_path = os.path.join(script_dir, 'typhoon_screen_logo.png')

program_icon = pygame.image.load(window_icon_path)
pygame.display.set_icon(program_icon)

screen_logo_surface = convert_png_to_surface(screen_logo_path)
screen_logo_rect = screen_logo_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

def display_start_screen():
    """Display the start screen with a solid background and the SVG logo."""
    screen.fill(color_background)
    screen.blit(screen_logo_surface, screen_logo_rect)
    pygame.display.update()

start_typing_session = lambda: messages.displayTypingScreen(screen, texts.fetch_random_text(),
                                                            (94, 94, 94), (0, 0, 0), (50, 50, 50),
                                                            SCREEN_WIDTH, SCREEN_HEIGHT, width_unit, height_unit)

scores.initialize_db()

app_running = True

while app_running:
    display_start_screen()
    pygame.time.wait(2000)  
    status  = start_typing_session()

    if status is None:
        app_running = False

pygame.quit()