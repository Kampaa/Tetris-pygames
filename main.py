import pygame,sys
from game import Game
from colors import Colors
#need to find font and color (low prio)

pygame.init()
title_font = pygame.font.Font(None, 40)


score_surface = title_font.render("Score", True, Colors.white)
next_surface = title_font.render("Next", True, Colors.white)
saved_surface = title_font.render("Saved", True, Colors.white)
game_over_surface = title_font.render("Game Over?? holy bad", True, Colors.white)


score_rect = pygame.Rect(620, 55, 170, 60)   # right top box
next_rect = pygame.Rect(620, 225, 170, 120)  # right middle box for next piece
music_surface = title_font.render("Music", True, Colors.white)
music_rect = pygame.Rect(620, 370, 170, 60)   # toggle box
volume_rect = pygame.Rect(620, 450, 170, 30)  
saved_rect = pygame.Rect(10, 225, 170, 120)  # left middle box for saved piece


screen = pygame.display.set_mode((800, 620))
pygame.display.set_caption("Kampa tetris rofla")

clock = pygame.time.Clock()
game = Game()

GAME_UPDATE = pygame.USEREVENT
pygame.time.set_timer(GAME_UPDATE, 200)

# game loop
volume_dragging = False  # add this flag before the loop

volume_dragging = False  # add this flag before the loop

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # --- Keyboard input ---
        if event.type == pygame.KEYDOWN:
            if game.game_over:
                game.game_over = False
                game.reset()

            if not game.game_over:
                if event.key == pygame.K_LEFT and GAME_UPDATE:
                    game.move_left()
                elif event.key == pygame.K_RIGHT and GAME_UPDATE:
                    game.move_right()
                elif event.key == pygame.K_DOWN and GAME_UPDATE:
                    game.move_down()
                elif event.key in (pygame.K_UP, pygame.K_x) and GAME_UPDATE:
                    game.rotate()
                elif event.key == pygame.K_c and GAME_UPDATE:
                    game.save_block()
                elif event.key == pygame.K_SPACE and GAME_UPDATE: 
                    game.hard_drop()

        # --- Mouse input (volume slider) ---
        if event.type == pygame.MOUSEBUTTONDOWN:
            if volume_rect.collidepoint(event.pos):
                volume_dragging = True
                relative_x = event.pos[0] - volume_rect.x
                new_volume = max(0, min(1, relative_x / volume_rect.width))
                pygame.mixer.music.set_volume(new_volume)

        elif event.type == pygame.MOUSEBUTTONUP:
            volume_dragging = False

        elif event.type == pygame.MOUSEMOTION and volume_dragging:
            relative_x = event.pos[0] - volume_rect.x
            new_volume = max(0, min(1, relative_x / volume_rect.width))
            pygame.mixer.music.set_volume(new_volume)

        # --- Timer update ---
        if event.type == GAME_UPDATE and not game.game_over:
            game.move_down()




    
    score_value_surface = title_font.render(str(game.score), True, Colors.white)
    screen.fill(Colors.dark_blue)

    
    screen.blit(score_surface, (665, 20 , 50, 50))
    screen.blit(next_surface, (665, 190 , 50, 50))
    screen.blit(saved_surface, (55, 190 , 50, 50))

    
    pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
    pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
    pygame.draw.rect(screen, Colors.light_blue, music_rect, 0, 10)
    screen.blit(music_surface, (665, 380))
    pygame.draw.rect(screen, Colors.light_blue, volume_rect, 2, 5)
    current_volume = int(pygame.mixer.music.get_volume() * 170)  # 0–170 pixels wide
    pygame.draw.rect(screen, Colors.white,
                 (volume_rect.x, volume_rect.y, current_volume, volume_rect.height), 0, 5)

    pygame.draw.rect(screen, Colors.light_blue, saved_rect, 0, 10)

 
    screen.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx,
                                                                  centery = score_rect.centery))

    
    if game.game_over == True:
        game.score = 0  
        screen.blit(game_over_surface, (400, 350 , 50, 50))

    game.draw(screen) 
    
    pygame.display.update()
    clock.tick(60)


    
    pygame.display.update()
    clock.tick(60)




pygame.quit()
