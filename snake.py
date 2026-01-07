import pygame
from sys import exit
from random import randint
import os
import sys
import random

pygame.init()
pygame.mixer.init()
pygame.display.set_caption('Snake')
clock = pygame.time.Clock()
screen = pygame.display.set_mode((650,450))

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

yum = pygame.mixer.Sound(resource_path('audio/yum.wav'))

def score(score_val):
    score_surface = text_font.render("Score: " + str(score_val), False, "green")
    score_rect = score_surface.get_rect(topleft =(25, 25))
    screen.blit(score_surface, score_rect)
    return score_val

def display_score(score_val):
    display_score_surface = text_font.render("Your score: " + str(score_val), False, "green")
    display_score_surface_rect = display_score_surface.get_rect(center=(325, 100))
    screen.blit(display_score_surface, display_score_surface_rect)

up = 1
left = 2
down = 3
right = 4
snake_motion_track = left
score_count = 0
dis_score = 0
can_press_key = False

# Text
text_font = pygame.font.Font(None, 50)
text_surface = text_font.render("Press Space to start", False, "green")
text_rect = text_surface.get_rect(center = (325, 225))

# Snake sprite
snake_body_square_rect = pygame.Rect(0,0,25,25)
snake_body_square_rect.center = (350,225)
snake_body_square_rect_list =[snake_body_square_rect]

# Apple sprite
apple_rect = pygame.Rect(randint(50,600), randint(50, 400), 25, 25)
apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)
while apple_rect.center == snake_body_square_rect_list[0].center:
    apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)

# White apple sprite
white_apple_rect = pygame.Rect(randint(50,600), randint(50, 400), 25, 25)
white_apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)
while white_apple_rect.center == snake_body_square_rect_list[0].center and white_apple_rect.center == apple_rect.center:
    white_apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)

time_for_white = False

# Timers
snake_ani_timer = pygame.USEREVENT + 1
pygame.time.set_timer(snake_ani_timer, 100)

white_apple_timer = pygame.USEREVENT + 2
pygame.time.set_timer(white_apple_timer, randint(7000, 17000))

# Game states
game_active = False
collision_with_white = 1

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            if can_press_key:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w:
                        if snake_motion_track == down: snake_motion_track = down
                        else: snake_motion_track = up
                    elif event.key == pygame.K_a:
                        if snake_motion_track == right: snake_motion_track = right
                        else: snake_motion_track = left
                    elif event.key == pygame.K_s:
                        if snake_motion_track == up: snake_motion_track = up
                        else: snake_motion_track = down
                    elif event.key == pygame.K_d:
                        if snake_motion_track == left: snake_motion_track = left
                        else: snake_motion_track = right
                    can_press_key = False

            if event.type == snake_ani_timer:
                if snake_motion_track == up:
                    old_positions = [old_seg_pos.center for old_seg_pos in snake_body_square_rect_list]
                    snake_body_square_rect.centery -= 25
                    for i in range(1, len(snake_body_square_rect_list)):
                        snake_body_square_rect_list[i].center = old_positions[i - 1]
                elif snake_motion_track == left:
                    old_positions = [old_seg_pos.center for old_seg_pos in snake_body_square_rect_list]
                    snake_body_square_rect.centerx -= 25
                    for i in range(1, len(snake_body_square_rect_list)):
                        snake_body_square_rect_list[i].center = old_positions[i - 1]
                elif snake_motion_track == down:
                    old_positions = [old_seg_pos.center for old_seg_pos in snake_body_square_rect_list]
                    snake_body_square_rect.centery += 25
                    for i in range(1, len(snake_body_square_rect_list)):
                        snake_body_square_rect_list[i].center = old_positions[i - 1]
                elif snake_motion_track == right:
                    old_positions = [old_seg_pos.center for old_seg_pos in snake_body_square_rect_list]
                    snake_body_square_rect.centerx += 25
                    for i in range(1, len(snake_body_square_rect_list)):
                        snake_body_square_rect_list[i].center = old_positions[i - 1]

                for i in range(2, len(snake_body_square_rect_list)):
                    if len(snake_body_square_rect_list) > 2:
                        if snake_body_square_rect_list[0].colliderect(snake_body_square_rect_list[i]):
                            game_active = False

                if snake_body_square_rect_list[0].centerx < 0:
                    y_val = snake_body_square_rect_list[0].centery
                    snake_body_square_rect_list[0].center = (650, y_val)
                elif snake_body_square_rect_list[0].centery < 0:
                    x_val = snake_body_square_rect_list[0].centerx
                    snake_body_square_rect_list[0].center = (x_val, 450)
                elif snake_body_square_rect_list[0].centerx > 650:
                    y_val = snake_body_square_rect_list[0].centery
                    snake_body_square_rect_list[0].center = (-25, y_val)
                elif snake_body_square_rect_list[0].centery > 450:
                    x_val = snake_body_square_rect_list[0].centerx
                    snake_body_square_rect_list[0].center = (x_val, -25)

                can_press_key = True

            screen.fill('black')

            if event.type == white_apple_timer:
                time_for_white = True

            pygame.draw.rect(screen, 'red', apple_rect)

            if time_for_white:
                pygame.draw.rect(screen, 'white', white_apple_rect)

                if snake_body_square_rect.colliderect(white_apple_rect):
                    time_for_white = False
                    yum.play()
                    white_apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)
                    while white_apple_rect.center == snake_body_square_rect_list[0].center and white_apple_rect.center == apple_rect.center:
                        white_apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)

                    if collision_with_white == 1:
                         collision_with_white = random.choice([i for i in range(1, 5) if i != 1])
                    elif collision_with_white == 2:
                         collision_with_white = random.choice([i for i in range(1, 5) if i != 2])
                    elif collision_with_white == 3:
                         collision_with_white = random.choice([i for i in range(1, 5) if i != 3])
                    elif collision_with_white == 4:
                         collision_with_white = random.choice([i for i in range(1, 5) if i != 4])

            if snake_body_square_rect.colliderect(apple_rect):
                apple_rect = pygame.Rect(randint(50, 600), randint(50, 400), 25, 25)
                apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)
                for i in snake_body_square_rect_list:
                    while apple_rect.center == i.center:
                        apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)
                snake_body_square_rect_list.append(pygame.Rect(-100,-100,25,25))
                score_count += 1
                yum.play()

            for rect in snake_body_square_rect_list:
                if collision_with_white == 1:
                    pygame.draw.rect(screen, 'green', rect)
                elif collision_with_white == 2:
                    pygame.draw.rect(screen, 'yellow', rect)
                elif collision_with_white == 3:
                    pygame.draw.rect(screen, 'orange', rect)
                elif collision_with_white == 4:
                    pygame.draw.rect(screen, 'blue', rect)

            dis_score = score(score_count)

        else:
             screen.fill("red")
             screen.blit(text_surface, text_rect)
             if dis_score > 0:
                display_score(dis_score)
             time_for_white = False
             collision_with_white = 1

             if event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_SPACE:
                     game_active = True
                     snake_body_square_rect_list = [snake_body_square_rect]
                     snake_body_square_rect.center = (350, 225)
                     apple_rect.center = (randint(1, 25) * 25, randint(1, 17) * 25)
                     snake_motion_track = 4
                     score_count = 0
                     dis_score = 0

    pygame.display.update()

    clock.tick(60)
