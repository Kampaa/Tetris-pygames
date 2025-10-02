import pygame,sys
from game import Game
from colors import Colors


pygame.init()
title_font = pygame.font.Font(None, 40)
score_surface = title_font.render("Score", True, Colors.white)
score_rect = pygame.Rect(620, 55, 170, 60)
title_font = pygame.font.Font(None, 40)
next_surface = title_font.render("Next", True, Colors.white)
game_over_surface = title_font.render("Game Over?? holy bad", True, Colors.white)

next_rect = pygame.Rect(620, 225, 170, 60)
screen = pygame.display.set_mode((800, 620))
pygame.display.set_caption("Kampa tetris rofla")

clock = pygame.time.Clock()

game = Game()

GAME_UPDATE = pygame.USEREVENT
pygame.time.set_timer(GAME_UPDATE, 200)

# game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if game.game_over == True:
                game.game_over = False
                game.reset()
            if event.key == pygame.K_LEFT and GAME_UPDATE and game.game_over == False:
                game.move_left()
            if event.key == pygame.K_RIGHT and GAME_UPDATE and game.game_over == False:
                game.move_right()
            if event.key == pygame.K_DOWN and GAME_UPDATE and game.game_over == False:
                game.move_down()
            if event.key in (pygame.K_UP, pygame.K_x) and GAME_UPDATE and game.game_over == False:
                game.rotate()
            if event.key == pygame.K_c and GAME_UPDATE and game.game_over == False:
                game.save_block()
            if event.key == pygame.K_SPACE and GAME_UPDATE and game.game_over == False: 
                game.hard_drop()
        if event.type == GAME_UPDATE and game.game_over == False:
            game.move_down()

    score_value_surface = title_font.render(str(game.score), True, Colors.white)
    screen.fill(Colors.dark_blue)
    screen.blit(score_surface, (665, 20 , 50, 50))
    screen.blit(next_surface, (665, 170 , 50, 50))
 
    pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
    screen.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx, centery = score_rect.centery))

   
    
    if game.game_over == True:
        game.score = 0  
        screen.blit (game_over_surface, (400, 350 , 50, 50))
    game.draw(screen) 
    
    

    
    pygame.display.update()
    clock.tick(60)



