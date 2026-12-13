import pygame
import os

def displayCreatorsInfo(screen, SCREEN_WIDTH, SCREEN_HEIGHT, width_unit, height_unit):
    in_view = True
    script_dir = os.path.dirname(os.path.abspath(__file__))
    background_image_path = os.path.join(script_dir, 'laptop.jpeg')
    pygame.init()

    background_image = pygame.image.load(background_image_path)
    background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(background_image, (0, 0))

    title_font = pygame.font.Font(None, 70)
    creator_font = pygame.font.Font(None, 40)
    button_font = pygame.font.Font(None, 50)
    white_color = (255, 255, 255)
    button_inactive_color = (50, 50, 200)  
    button_active_color = (100, 100, 255)  

    title_text = title_font.render("Project By", True, white_color)
    title_rect = title_text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 9))
    screen.blit(title_text, title_rect)

    creators = [
        "Md. Ahnaf Hasan Rhythm (22235103354)",
        "Md. Abidur Rahman Neloy (22235103323)",
        "Abul Kashem Showrav (22235103622)",
        "Shekh Tanvir Uddin (22235103361)",
    ]

    y_offset = SCREEN_HEIGHT / 6
    spacing = height_unit * 70
    for creator in creators:
        creator_text = creator_font.render(creator, True, white_color)
        creator_rect = creator_text.get_rect(center=(SCREEN_WIDTH / 2, y_offset))
        screen.blit(creator_text, creator_rect)
        y_offset += spacing

    button_width, button_height = width_unit * 300, height_unit * 80
    button_rect = pygame.Rect(
        (SCREEN_WIDTH - button_width) / 2,
        SCREEN_HEIGHT - height_unit * 150,
        button_width,
        button_height,
    )

    while in_view:
        screen.blit(background_image, (0, 0))  
        screen.blit(title_text, title_rect)  

        y_offset = SCREEN_HEIGHT / 6
        for creator in creators:
            creator_text = creator_font.render(creator, True, white_color)
            creator_rect = creator_text.get_rect(center=(SCREEN_WIDTH / 2, y_offset))
            screen.blit(creator_text, creator_rect)
            y_offset += spacing

        mouse_pos = pygame.mouse.get_pos()
        if button_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, button_active_color, button_rect, border_radius=15)
        else:
            pygame.draw.rect(screen, button_inactive_color, button_rect, border_radius=15)

        button_text = button_font.render("Return", True, white_color)
        button_text_rect = button_text.get_rect(center=button_rect.center)
        screen.blit(button_text, button_text_rect)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return pygame.QUIT
            if event.type == pygame.MOUSEBUTTONDOWN and button_rect.collidepoint(mouse_pos):
                return