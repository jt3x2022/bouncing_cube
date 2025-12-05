import pygame
import os
import math
import random

pygame.init()

os.chdir(os.path.dirname(os.path.abspath(__file__))) #initilalize folder to current work folder

screenx = 1080
screeny = 720
screen = pygame.display.set_mode((screenx, screeny))
pygame.display.set_caption("Pong v1")

game = False
running = True
clock = pygame.time.Clock()

font = pygame.font.Font("pixel.ttf", 60)
win_font = pygame.font.Font("pixel.ttf", 60)
subtext = pygame.font.Font("pixel.ttf", 10)
author = subtext.render("Pong remake v1.0 by JJ, Last update 5/12/2025", True, (255, 255, 255))
width_sub = author.get_width()
start_button = pygame.image.load('start.png').convert_alpha()
start_button = pygame.transform.scale(start_button, (340, 340))
dash = pygame.image.load('dash.png').convert_alpha()
while running:
    
    win_left = 0
    win_right = 0
    win = 3    
    #paddle config
    paddle_size = [28, 150]
    paddle1 = [100, (720-paddle_size[1])/2, 0] #x, y, paddle centre
    paddle2 = [1080 - (100 + paddle_size[0]), (720-paddle_size[1])/2, 0]
    movement = 500

    #ball config
    speed = 600
    circle = [540, 360, 15]
    c_dir_deg = random.uniform(-20, 20) #circle direction degress
    relative_intersect = 0
    normal = 0
    
    just_reset = True
    mousex, mousey, = pygame.mouse.get_pos()
    buttons = pygame.mouse.get_pressed()
    
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    if (mousex >= (screenx / 2 - 170) and mousex <= (screenx / 2 + 170)) and (mousey >= 270 and mousey <= 450):
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        if buttons[0]:
            win_left = 0
            win_right = 0
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            game = True
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
    
    while game: #first start loop
        #initialize
        dt = clock.tick(60) / 1000
        speed = 600
        speed = min(speed + 10 * dt, 1200)
        fps = round(clock.get_fps())
        dyna_movement = dt * movement
        p_off = 721 - paddle_size[1]
        paddle1[2] = paddle1[1] + (paddle_size[1] / 2)
        paddle2[2] = paddle2[1] + (paddle_size[1] / 2)
        angle_rad = math.radians(c_dir_deg)

        if just_reset:
            c_dir_deg = 0
            just_reset = False
            continue

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                game = False


        #paddle movement
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_a] or keys[pygame.K_w]) and paddle1[1] > -1:
            paddle1[1] = (paddle1[1] - dyna_movement)
        if (keys[pygame.K_d] or keys[pygame.K_s]) and paddle1[1] < p_off:
            paddle1[1] = (paddle1[1] + dyna_movement)
        if (keys[pygame.K_LEFT] or keys[pygame.K_UP]) and paddle2[1] > -1:
            paddle2[1] = (paddle2[1] - dyna_movement)
        if (keys[pygame.K_RIGHT] or keys[pygame.K_DOWN]) and paddle2[1] < p_off:
            paddle2[1] = (paddle2[1] + dyna_movement)

        #circle movement
        circle[0] = circle[0] + dt * speed * math.cos(angle_rad)
        circle[1] = circle[1] - dt * speed * math.sin(angle_rad)

        #display
        screen.fill("black")
        pygame.draw.circle(screen, "white", (int(circle[0]), int(circle[1])) , circle[2], 0)
        pygame.draw.rect(screen, "white", (paddle1[0], paddle1[1] , paddle_size[0], paddle_size[1])) #paddle 1
        pygame.draw.rect(screen, "white", (paddle2[0], paddle2[1] , paddle_size[0], paddle_size[1]))
        screen.blit(dash, (screenx / 2 - 250, 0))
        screen.blit(dash, (screenx / 2 - 250, 500))
        left_score = font.render(str(win_left), True, (255, 255, 255))
        left_offset = left_score.get_width()
        right_score = font.render(str(win_right), True, (255, 255, 255))
        screen.blit(left_score, (screenx / 2 - (100 + left_offset / 2), 100))
        screen.blit(right_score, (screenx / 2 + 100, 100))
        
        pygame.display.update()      
        

        #circle logic
        if circle[0] + circle[2] >= screenx:
            circle = [540, 360, 15]
            c_dir_deg = 0
            speed = 600
            win_left += 1
            just_reset = True
        
        if circle[0] - circle[2] <= 0:
            circle = [540, 360, 15]
            c_dir_deg = 180
            speed = 600
            win_right += 1
            just_reset = True
        
        if circle[1] + circle[2] >= screeny:
            c_dir_deg = 360 - c_dir_deg
            circle[1] = screeny - circle[2]
        
        if circle[1] - circle[2] <= 0:
            c_dir_deg = 360 - c_dir_deg
            circle[1] = circle[2]
        
        if circle[0] + circle[2] >= paddle2[0] and not circle[0] > paddle2[0] and circle[1] >= paddle2[1] and circle[1] <= paddle2[1] + paddle_size[1]:
            relative_intersect = circle[1] - paddle2[2]
            normal = relative_intersect / (paddle_size[1] / 2)
            c_dir_deg = 180 + (normal * 60)
        
        if circle[0] - circle[2] <= paddle1[0] + paddle_size[0] and not circle[0] < paddle1[0] and circle[1] >= paddle1[1] and circle[1] <= paddle1[1] + paddle_size[1]:
            relative_intersect = circle[1] - paddle1[2]
            normal = relative_intersect / (paddle_size[1] / 2)
            c_dir_deg = normal * 60
        
        if win_left == 5 or win_right == 5: #end game statment
            if win_left > win_right:
                left_win = win_font.render("LEFT WINS", True, (255, 255, 255))
                left_win_width = left_win.get_width()
                screen.blit(left_win, (screenx / 2 - left_win_width / 2, screeny / 2))
                pygame.display.update()
                pygame.time.wait(3000)
                game = False
            else:
                right_win = win_font.render("RIGHT WINS", True, (255, 255, 255))
                right_win_width = right_win.get_width()
                screen.blit(right_win, (screenx / 2 - left_win_width / 2, screeny / 2))
                pygame.display.update()
                pygame.time.wait(3000)
                game = False
            game = False
            

    screen.fill("black")
    screen.blit(start_button, ((screenx / 2) - (340 / 2), (screeny / 2) - (340 / 2)))
    screen.blit(author, ((screenx - width_sub - 20), 700))
    pygame.display.update()

pygame.quit()


def font_boiler():
    font = pygame.font.SysFont("Arial", 30)
    text_surface = font.render("123 HELLO", True, (255, 255, 255))
    screen.blit(text_surface, (200, 200))
    fpsc = font.render(str(fps), True, (255, 255, 255))
    screen.blit(fpsc, (200, 200))