import os
import pygame
import pygame.freetype
import time
import texts
import scores
import credits

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def _asset_path(filename):
    return os.path.join(SCRIPT_DIR, filename)

def displayFullText(surface, message_text, fg_text_color, bg_text_color, screen_width, screen_height):
    font = pygame.freetype.Font(None, 35)  
    font.origin = True
    text_rect = pygame.Rect(50, 50, screen_width - 100, screen_height - 200)  
    text_surface = pygame.Surface((text_rect.width, text_rect.height))
    text_surface.fill(bg_text_color)
    rendered_lines = []
    words = message_text.split(" ")
    current_line = ""
    space_width = font.get_rect(" ").width  
    max_width = text_rect.width - 20  
    for word in words:
        test_line = f"{current_line} {word}".strip()
        line_width = font.get_rect(test_line).width
        if line_width <= max_width:
            current_line = test_line
        else:
            rendered_lines.append(current_line)
            current_line = word
    if current_line:
        rendered_lines.append(current_line)
    return rendered_lines, text_surface, font, text_rect

def displayTypingMetrics(surface, screen_width, screen_height, height_unit, speed, accuracy):
    font = pygame.font.Font(_asset_path("Copperplate_Bold.ttf"), 20)
    accuracy = f"{accuracy:.2f}"  
    speed = f"{speed:.2f}"  
    accuracy_text1 = font.render("Accuracy : ", True, (196, 196, 196, 0.8))
    accuracy_text = font.render(accuracy, True, (196, 196, 196, 0.8))
    speed_text1 = font.render("WPM         : ", True, (196, 196, 196, 0.8))
    speed_text = font.render(speed, True, (196, 196, 196, 0.8))
    accuracy_rect1 = accuracy_text1.get_rect(center=(screen_width / 2 - 110, screen_height - 400 * height_unit))
    accuracy_rect = accuracy_text.get_rect(center=(screen_width / 2 + 70, screen_height - 400 * height_unit))
    speed_rect1 = speed_text1.get_rect(center=(screen_width / 2 - 110, screen_height - 350 * height_unit))
    speed_rect = speed_text.get_rect(center=(screen_width / 2 + 70, screen_height - 350 * height_unit))
    surface.blit(accuracy_text1, accuracy_rect1)
    surface.blit(accuracy_text, accuracy_rect)
    surface.blit(speed_text1, speed_rect1)
    surface.blit(speed_text, speed_rect)
    
def calculateTypingPerformance(start_time, error_count, total_chars):
    if not start_time:
        return 0, 100  
    elapsed_minutes = (time.time() - start_time) / 60
    words_typed = total_chars / 5
    speed = words_typed // elapsed_minutes if elapsed_minutes > 0 else 0
    accuracy = max(0, 100 - round(error_count / total_chars * 100, 2)) if total_chars > 0 else 100
    return speed, accuracy
def showTypingResults(
    surface, start_time, error_count, total_chars, bg_color, bg_text_color, fg_text_color, screen_width, screen_height, width_unit, height_unit
):
    surface.fill(bg_color)
    speed, accuracy = calculateTypingPerformance(start_time, error_count, total_chars)
    end_time = time.time()
    time_taken = end_time - start_time
    time_minutes = int(time_taken // 60)  
    time_seconds = int(time_taken % 60)  
    time_text = f"Time taken: {time_minutes:02}:{time_seconds:02}"  
    is_high_score = scores.is_high_score(speed)  
    if is_high_score:
        username = scores.prompt_for_username(surface, screen_width, screen_height, width_unit, height_unit)
        username = username or "Player"  
        scores.save_score(username, speed, accuracy)
    font = pygame.font.Font(_asset_path("koliko-regular.ttf"), 50)
    text_color = (64, 224, 208)  
    speed_text = font.render(f"Your average WPM: {speed}", True, text_color)
    accuracy_text = font.render(f"Your average accuracy: {round(accuracy,2)}%", True, text_color)
    time_text_render = font.render(time_text, True, text_color)
    speed_rect = speed_text.get_rect(center=(screen_width / 2, screen_height / 4))
    accuracy_rect = accuracy_text.get_rect(center=(screen_width / 2, screen_height / 3))
    time_rect = time_text_render.get_rect(center=(screen_width / 2, screen_height / 2.5))
    rect_width = max(speed_rect.width, accuracy_rect.width, time_rect.width) + 40  
    rect_height = speed_rect.height + accuracy_rect.height + time_rect.height + 80  
    rect_x = (screen_width - rect_width) / 2
    rect_y = (screen_height / 4 - 60)  
    bg_rect = pygame.Surface((rect_width, rect_height), pygame.SRCALPHA)
    bg_rect.fill((0, 0, 0, 150))  
    surface.blit(bg_rect, (rect_x, rect_y))
    surface.blit(speed_text, speed_rect)
    surface.blit(accuracy_text, accuracy_rect)
    surface.blit(time_text_render, time_rect)
    retry_img = pygame.image.load(_asset_path("reload.png"))  
    retry_img = pygame.transform.scale(retry_img, (int(width_unit * 150), int(height_unit * 100)))  
    retry_rect = retry_img.get_rect(center=(screen_width / 2, screen_height / 2 + rect_height / 2 + 60))
    while True:
        for event in pygame.event.get():
            mouse_pos = pygame.mouse.get_pos()
            if event.type == pygame.QUIT:
                return  
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if retry_rect.collidepoint(mouse_pos):
                    return displayTypingScreen(
                        surface, texts.fetch_random_text(), bg_color, bg_text_color, fg_text_color,
                        screen_width, screen_height, width_unit, height_unit
                    )
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  
                    return displayTypingScreen(
                        surface, texts.fetch_random_text(), bg_color, bg_text_color, fg_text_color,
                        screen_width, screen_height, width_unit, height_unit
                    )
        surface.fill(bg_color)
        surface.blit(bg_rect, (rect_x, rect_y))  
        surface.blit(speed_text, speed_rect)
        surface.blit(accuracy_text, accuracy_rect)
        surface.blit(time_text_render, time_rect)
        surface.blit(retry_img, retry_rect)  
        pygame.display.update()
def displayTypingScreen(surface, message_text, bg_color, bg_text_color, fg_text_color, screen_width, screen_height, width_unit, height_unit):
    font = pygame.freetype.Font(_asset_path("LS-Phoenica-Regular.ttf"), 35)
    font.origin = True
    x_margin = width_unit * 100
    y_margin = height_unit * 400
    line_spacing = height_unit * 20
    max_line_width = screen_width - 2 * x_margin
    letter_spacing = 5  
    words = message_text.split(" ")
    lines = []
    current_line = []
    current_line_width = 0
    space_width = font.get_rect(" ").width
    for word in words:
        word_width = sum(font.get_rect(char).width + letter_spacing for char in word) - letter_spacing
        if current_line_width + word_width + (len(current_line) * space_width) <= max_line_width:
            current_line.append(word)
            current_line_width += word_width
        else:
            lines.append(current_line)
            current_line = [word]
            current_line_width = word_width
    if current_line:
        lines.append(current_line)
    curr_pos = 0
    error_count = 0
    incorrect_positions = set()  
    total_chars = len(message_text)
    start_time = None
    speed, accuracy = 0, 100
    time_check = 0
    leaderboard_logo = pygame.image.load(_asset_path("leaderboard.png"))
    leaderboard_logo = pygame.transform.scale(leaderboard_logo, (int(width_unit * 100), int(height_unit * 150)))
    leaderboard_logo_rect = leaderboard_logo.get_rect()
    leaderboard_logo_rect.topleft = (screen_width - width_unit * 220, height_unit * 50)
    top_left_logo = pygame.image.load(_asset_path("typhoon_full.png"))
    top_left_logo = pygame.transform.scale(top_left_logo, (int(width_unit * 200), int(height_unit * 250)))
    top_left_logo_rect = top_left_logo.get_rect()
    top_left_logo_rect.topleft = (width_unit * 50, height_unit * 20)
    restart_logo = pygame.image.load(_asset_path("reload.png"))
    restart_logo = pygame.transform.scale(restart_logo, (int(width_unit * 100), int(height_unit * 150)))
    restart_logo_rect = restart_logo.get_rect()
    restart_logo_rect.center = (screen_width / 2 - 30, screen_height / 2 + height_unit * 200)
    credits_font = pygame.freetype.Font(_asset_path("Centric_Geo_SG_Medium.ttf"), 25)
    credits_text = "Credits"
    credits_color = (196, 196, 196)
    credits_hover_color = (150, 150, 150)
    credits_rect = credits_font.get_rect(credits_text)
    credits_rect.topleft = (screen_width / 2 - width_unit - 50, screen_height - height_unit * 150)
    while True:
        if time.time() - time_check > 1.5 and total_chars > 1:
            speed, accuracy = calculateTypingPerformance(start_time, error_count, curr_pos)
            time_check = time.time()
        mouse_pos = pygame.mouse.get_pos()
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_TAB:  
                    return displayTypingScreen(
                        surface, texts.fetch_random_text(), bg_color, bg_text_color, fg_text_color,
                        screen_width, screen_height, width_unit, height_unit
                    )
                if not start_time:
                    start_time = time.time()
                if curr_pos < total_chars:
                    if message_text[curr_pos] == " " and event.key == pygame.K_SPACE:
                        curr_pos += 1
                    elif message_text[curr_pos] != " " and event.unicode == message_text[curr_pos]:
                        curr_pos += 1
                    else:  
                        incorrect_positions.add(curr_pos)  
                        error_count += 1
                if curr_pos == total_chars:  
                    return showTypingResults(surface, start_time, error_count, total_chars, bg_color, bg_text_color, fg_text_color, screen_width, screen_height, width_unit, height_unit)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if restart_logo_rect.collidepoint(mouse_pos):  
                    return displayTypingScreen(
                        surface, texts.fetch_random_text(), bg_color, bg_text_color, fg_text_color,
                        screen_width, screen_height, width_unit, height_unit
                    )
                if leaderboard_logo_rect.collidepoint(mouse_pos):
                    scores.display_leaderboard(surface, screen_width, screen_height, width_unit, height_unit)
                if credits_rect.collidepoint(mouse_pos):
                    credits.displayCreatorsInfo(surface, screen_width, screen_height, width_unit, height_unit)
        surface.fill(bg_color)
        displayTypingMetrics(surface, screen_width, screen_height, height_unit, speed, accuracy)
        y_pos = y_margin
        char_index = 0
        for line in lines:
            x_pos = x_margin
            for word in line:
                for char in word:
                    if char_index in incorrect_positions:
                        char_color = "red"  
                    elif char_index < curr_pos:
                        char_color = fg_text_color  
                    elif char_index == curr_pos:
                        char_color = (255, 255, 255)  
                    else:
                        char_color = bg_text_color  
                    font.render_to(surface, (x_pos, y_pos), char, char_color)
                    x_pos += font.get_rect(char).width + letter_spacing
                    char_index += 1
                if char_index < total_chars and message_text[char_index] == " ":
                    if char_index in incorrect_positions:
                        space_char = " "  
                        space_color = "red"  
                    elif char_index < curr_pos:
                        space_char = " "  
                        space_color = fg_text_color  
                    elif char_index == curr_pos:
                        space_char = "_"  
                        space_color = (255, 255, 255)
                    else:
                        space_char = " "  
                        space_color = bg_text_color  
                    font.render_to(surface, (x_pos, y_pos), space_char, space_color)
                    x_pos += space_width
                    char_index += 1
            y_pos += font.get_sized_height() + line_spacing
        current_color = credits_hover_color if credits_rect.collidepoint(mouse_pos) else credits_color
        credits_font.render_to(surface, credits_rect.topleft, credits_text, current_color)
        surface.blit(leaderboard_logo, leaderboard_logo_rect)
        surface.blit(top_left_logo, top_left_logo_rect)
        surface.blit(restart_logo, restart_logo_rect)
        pygame.display.flip()

