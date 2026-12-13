import pygame
import mysql.connector
import os
from db_config import get_db_config

def connect_db():
    return mysql.connector.connect(**get_db_config())

def initialize_db():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leaderboard (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) NOT NULL,
            wpm INT NOT NULL,
            accuracy FLOAT NOT NULL
        )
    """)

    connection.commit()
    cursor.close()
    connection.close()
script_dir = os.path.dirname(os.path.abspath(__file__))

background_image_path = os.path.join(script_dir, 'keys.jpeg')

pygame.init()
background_image = pygame.image.load(background_image_path)
background_image = pygame.transform.scale(background_image, (pygame.display.Info().current_w // 1.2, pygame.display.Info().current_h // 1.2))

def save_score(username, wpm, accuracy):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT wpm, accuracy FROM leaderboard WHERE username = %s", (username,))
    result = cursor.fetchone()

    if result:

        if wpm > result[0]:
            cursor.execute("UPDATE leaderboard SET wpm = %s, accuracy = %s WHERE username = %s", (wpm, accuracy, username))
    else:

        cursor.execute("INSERT INTO leaderboard (username, wpm, accuracy) VALUES (%s, %s, %s)", (username, wpm, accuracy))

    connection.commit()
    cursor.close()
    connection.close()

def is_high_score(wpm):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT MAX(wpm) FROM leaderboard")
    result = cursor.fetchone()
    cursor.close()
    connection.close()

    return result[0] is None or wpm > result[0]

def get_leaderboard():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT username, wpm, accuracy FROM leaderboard ORDER BY wpm DESC LIMIT 10")
    results = cursor.fetchall()
    cursor.close()
    connection.close()
    return results

def prompt_for_username(surface, width, height, width_unit, height_unit):

    pygame.font.init()
    title_font = pygame.font.SysFont(None, 70)
    label_font = pygame.font.SysFont(None, 40)
    input_font = pygame.font.SysFont(None, 50)

    input_box = pygame.Rect(width / 2 - width_unit * 150, height / 2, width_unit * 300, height_unit * 100)
    active = False
    username = ""

    color_inactive = (200, 200, 200)  
    color_active = (255, 255, 255)    
    border_color = (0, 0, 0)          
    color = color_inactive

    title = title_font.render("New High Score!", True, (255, 255, 255))
    prompt = label_font.render("Enter your username:", True, (255, 255, 255))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            if event.type == pygame.MOUSEBUTTONDOWN:

                if input_box.collidepoint(event.pos):
                    active = True
                else:
                    active = False
                color = color_active if active else color_inactive
            if event.type == pygame.KEYDOWN:
                if active:
                    if event.key == pygame.K_RETURN:

                        return username.strip()
                    elif event.key == pygame.K_BACKSPACE:

                        username = username[:-1]
                    else:

                        username += event.unicode

        surface.fill((66, 144, 245))  

        surface.blit(title, (width / 2 - title.get_width() / 2, height / 3))
        surface.blit(prompt, (width / 2 - prompt.get_width() / 2, height / 2 - height_unit * 120))

        pygame.draw.rect(surface, border_color, input_box, border_radius=10, width=2)  
        pygame.draw.rect(surface, color, input_box.inflate(-4, -4), border_radius=10)  

        text_surface = input_font.render(username, True, (0, 0, 0))
        surface.blit(text_surface, (input_box.x + 10, input_box.y + input_box.height / 4))  

        pygame.display.flip()

def check_and_save_high_score(surface, wpm, accuracy, width, height, width_unit, height_unit):
    if is_high_score(wpm):
        username = prompt_for_username(surface, width, height, width_unit, height_unit)
        if username:
            save_score(username, wpm, accuracy)

def display_leaderboard(screen, width, height, width_unit, height_unit):
    font = pygame.font.SysFont(None, 33)
    title_font = pygame.font.Font(os.path.join(script_dir, "Centric_Geo_SG_Medium.ttf"), 50)
    header_font = pygame.font.Font(os.path.join(script_dir, "koliko-regular.ttf"), 35)

    screen.fill((30, 30, 30))  
    screen.blit(background_image, (0, 0))  

    title = title_font.render("Leaderboard", True, (255, 255, 255))
    screen.blit(title, (width / 2 - title.get_width() / 2, height_unit * 30))

    panel_width = width - width_unit * 200
    panel_height = height - height_unit * 300
    panel_x = (width - panel_width) // 2
    panel_y = height_unit * 120
    panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
    pygame.draw.rect(screen, (50, 50, 50), panel_rect)  
    pygame.draw.rect(screen, (255, 255, 255), panel_rect, 2)  

    headers = ["Rank", "Username", "WPM", "Accuracy"]
    header_x_positions = [
        panel_x + width_unit * 20 -2,
        panel_x + width_unit * 200 -2,
        panel_x + width_unit * 500 -2,
        panel_x + width_unit * 700 -2,
    ]
    for i, header in enumerate(headers):
        header_text = header_font.render(header, True, (255, 215, 0))  
        screen.blit(header_text, (header_x_positions[i], panel_y + height_unit * 4))

    leaderboard = get_leaderboard()

    row_y = panel_y + height_unit * 80
    row_height = height_unit * 60
    for index, entry in enumerate(leaderboard):

        row_color = (40, 40, 40) if index % 2 == 0 else (60, 60, 60)
        row_rect = pygame.Rect(panel_x + 2, row_y - 5, panel_width - 4, row_height)
        pygame.draw.rect(screen, row_color, row_rect)

        row_texts = [
            f"{index + 1}",
            entry[0],
            f"{entry[1]}",
            f"{entry[2]:.2f}%",
        ]
        for i, text in enumerate(row_texts):
            text_surface = font.render(text, True, (255, 255, 255))
            screen.blit(text_surface, (header_x_positions[i], row_y))
        row_y += row_height

    return_button = pygame.Rect(width / 2 - width_unit * 150, height - height_unit * 150, width_unit * 300, height_unit * 100)
    mouse_x, mouse_y = pygame.mouse.get_pos()
    if return_button.collidepoint(mouse_x, mouse_y):
        pygame.draw.rect(screen, (0, 100, 200), return_button)  
    else:
        pygame.draw.rect(screen, (0, 80, 150), return_button)  

    button_font = pygame.font.SysFont(None, 50)
    button_text = button_font.render("Return", True, (255, 255, 255))
    screen.blit(button_text, (return_button.x + (return_button.width - button_text.get_width()) / 2, return_button.y + (return_button.height - button_text.get_height()) / 2))

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return pygame.QUIT
            if event.type == pygame.MOUSEBUTTONDOWN:
                if return_button.collidepoint(pygame.mouse.get_pos()):
                    return