#challenging target practice


import pygame
import sys

pygame.init()


screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Target Practice")


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)

clock = pygame.time.Clock()


ship_speed = 5
bullet_speed = 8
original_target_speed = 4
target_speed = original_target_speed
max_misses = 3


font = pygame.font.SysFont(None, 36)
button_font = pygame.font.SysFont(None, 40)


ship = pygame.Rect(50, 275, 50, 50)
target = pygame.Rect(730, 250, 30, 100)


bullets = []


misses = 0
game_active = False
moving_up = False
moving_down = False
target_direction = 1


play_button = pygame.Rect(325, 260, 150, 60)


def start_game():
    global misses, game_active, bullets
    global target_speed, target_direction

    misses = 0
    bullets = []

    ship.y = 275
    target.y = 250

    
    target_speed = original_target_speed
    target_direction = 1

    game_active = True
    pygame.mouse.set_visible(False)


def draw_play_button():
    pygame.draw.rect(screen, GREEN, play_button)
    text = button_font.render("PLAY", True, BLACK)
    text_rect = text.get_rect(center=play_button.center)
    screen.blit(text, text_rect)



while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                moving_up = True

            elif event.key == pygame.K_DOWN:
                moving_down = True

            elif event.key == pygame.K_SPACE and game_active:
                bullet = pygame.Rect(
                    ship.right, ship.centery - 3, 15, 6
                )
                bullets.append(bullet)

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                moving_up = False

            elif event.key == pygame.K_DOWN:
                moving_down = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if play_button.collidepoint(event.pos):
                if not game_active:
                    start_game()

    if game_active:

        
        if moving_up and ship.top > 0:
            ship.y -= ship_speed

        if moving_down and ship.bottom < 600:
            ship.y += ship_speed

        
        target.y += target_speed * target_direction

        if target.top <= 0:
            target_direction = 1

        elif target.bottom >= 600:
            target_direction = -1

        
        for bullet in bullets[:]:
            bullet.x += bullet_speed

            
            if bullet.colliderect(target):
                bullets.remove(bullet)

                
                target_speed += 1

                continue

            
            if bullet.left > 800:
                bullets.remove(bullet)
                misses += 1

                if misses >= max_misses:
                    game_active = False
                    pygame.mouse.set_visible(True)
                    break

    
    screen.fill(BLACK)

    if game_active:

        pygame.draw.rect(screen, BLUE, ship)
        pygame.draw.rect(screen, GREEN, target)

        for bullet in bullets:
            pygame.draw.rect(screen, WHITE, bullet)

        misses_text = font.render(
            f"Misses: {misses}/{max_misses}", True, WHITE
        )
        screen.blit(misses_text, (10, 10))

        speed_text = font.render(
            f"Target Speed: {target_speed}", True, WHITE
        )
        screen.blit(speed_text, (10, 45))

    else:
        draw_play_button()

        if misses >= max_misses:
            game_over_text = font.render(
                "Game Over! Try Again.", True, WHITE
            )
            screen.blit(
                game_over_text,
                game_over_text.get_rect(center=(400, 200))
            )

    pygame.display.flip()
    clock.tick(60)
