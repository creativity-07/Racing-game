import pygame
from car import Car, Player2Car, AICar
from track import Track

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Game")

# Colors
WHITE = (255, 255, 255)

# Game loop
def game_menu():
    run = True
    while run:
        WIN.fill(WHITE)
        font = pygame.font.Font(None, 50)
        pvp_text = font.render("1. PvP Mode", True, (0,0,0))
        pve_text = font.render("2. PvE Mode", True, (0,0,0))
        WIN.blit(pvp_text, (WIDTH/2 - pvp_text.get_width()/2, 200))
        WIN.blit(pve_text, (WIDTH/2 - pve_text.get_width()/2, 300))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    track_selection_menu("pvp")
                    run = False
                if event.key == pygame.K_2:
                    track_selection_menu("pve")
                    run = False
    pygame.quit()

def track_selection_menu(game_mode):
    run = True
    while run:
        WIN.fill(WHITE)
        font = pygame.font.Font(None, 50)
        desert_text = font.render("1. Desert Track", True, (0,0,0))
        WIN.blit(desert_text, (WIDTH/2 - desert_text.get_width()/2, 200))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    character_selection_menu(game_mode, "desert")
                    run = False
    pygame.quit()

def character_selection_menu(game_mode, track_theme):
    player1_creature = 1
    player2_creature = 1
    
    if game_mode == "pvp":
        # Player 1 chooses
        player1_creature = choose_creature_menu("Player 1")
        # Player 2 chooses
        player2_creature = choose_creature_menu("Player 2")
    else: # pve
        player1_creature = choose_creature_menu("Player 1")
        # AI gets a default creature
        player2_creature = 2

    main(game_mode, track_theme, player1_creature, player2_creature)

def choose_creature_menu(player_text):
    run = True
    selection = 1
    while run:
        WIN.fill(WHITE)
        font = pygame.font.Font(None, 50)
        title_text = font.render(f"{player_text}, choose your creature:", True, (0,0,0))
        WIN.blit(title_text, (WIDTH/2 - title_text.get_width()/2, 50))
        
        # Display creature options
        from car import get_creature_graphic
        creature1_img = get_creature_graphic(1, (255,0,0))
        creature2_img = get_creature_graphic(2, (255,0,0))
        creature3_img = get_creature_graphic(3, (255,0,0))
        WIN.blit(creature1_img, (150, 200))
        WIN.blit(creature2_img, (350, 200))
        WIN.blit(creature3_img, (550, 200))

        font_small = pygame.font.Font(None, 30)
        text1 = font_small.render("1", True, (0,0,0))
        text2 = font_small.render("2", True, (0,0,0))
        text3 = font_small.render("3", True, (0,0,0))
        WIN.blit(text1, (170, 250))
        WIN.blit(text2, (370, 250))
        WIN.blit(text3, (570, 250))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return 1
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1
                if event.key == pygame.K_2:
                    return 2
                if event.key == pygame.K_3:
                    return 3
    return 1


def main(game_mode, track_theme, p1_creature, p2_creature):
    run = True
    clock = pygame.time.Clock()

    all_sprites = pygame.sprite.Group()
    player_car = Car(WIDTH // 2, HEIGHT - 50, p1_creature)
    all_sprites.add(player_car)

    if game_mode == "pve":
        ai_car = AICar(WIDTH // 2 - 100, HEIGHT - 50, p2_creature)
        all_sprites.add(ai_car)
    elif game_mode == "pvp":
        player2_car = Player2Car(WIDTH // 2 - 100, HEIGHT - 50, p2_creature)
        all_sprites.add(player2_car)


    track = Track(track_theme)
    winner = None

    while run:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        for sprite in all_sprites:
            win_status = sprite.update(track.bounds, track.finish_line)
            if win_status:
                winner = win_status
                run = False

        track.draw(WIN)
        all_sprites.draw(WIN)
        pygame.display.update()

    if winner:
        font = pygame.font.Font(None, 100)
        if winner == "player1":
            text = font.render("Player 1 Wins!", True, (255,0,0))
        elif winner == "player2":
            text = font.render("Player 2 Wins!", True, (0,255,0))
        else:
            text = font.render("AI Wins!", True, (0,0,255))
        WIN.blit(text, (WIDTH/2 - text.get_width()/2, HEIGHT/2 - text.get_height()/2))
        pygame.display.update()
        pygame.time.wait(3000)
    
    game_menu()


if __name__ == "__main__":
    game_menu()
