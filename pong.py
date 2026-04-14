import pygame
import sys

# --- 1. Configurações Iniciais ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong - Teste Offline")
clock = pygame.time.Clock()

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Tamanhos
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 100
BALL_SIZE = 15

# --- 2. Criando os Objetos do Jogo ---
# Rect(x, y, largura, altura)
player1 = pygame.Rect(30, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
player2 = pygame.Rect(WIDTH - 30 - PADDLE_WIDTH, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)

# Velocidades
paddle_speed = 7
ball_speed_x = 6
ball_speed_y = 6

# Placar
score1, score2 = 0, 0
font = pygame.font.Font(None, 74)

# --- 3. Loop Principal do Jogo ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    #  Jogador 1 (W e S)
    if keys[pygame.K_w] and player1.top > 0:
        player1.y -= paddle_speed
    if keys[pygame.K_s] and player1.bottom < HEIGHT:
        player1.y += paddle_speed

    #  Jogador 2 (Setas Cima e Baixo)
    if keys[pygame.K_UP] and player2.top > 0:
        player2.y -= paddle_speed
    if keys[pygame.K_DOWN] and player2.bottom < HEIGHT:
        player2.y += paddle_speed

    # Bolinha
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_speed_x *= -1

    # Gol do Jogador 2 
    if ball.left <= 0:
        score2 += 1
        ball.center = (WIDTH//2, HEIGHT//2) # Reseta a bolinha no meio
        ball_speed_x *= -1 # Inverte a direção do saque

    # Gol do Jogador 1 
    if ball.right >= WIDTH:
        score1 += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1

    # Desenhar os gráficos na tela
    screen.fill(BLACK) 
    pygame.draw.rect(screen, WHITE, player1) 
    pygame.draw.rect(screen, WHITE, player2) 
    pygame.draw.ellipse(screen, WHITE, ball) 
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    # Desenhar o Placar
    score_text = font.render(f"{score1}   {score2}", True, WHITE)
    screen.blit(score_text, (WIDTH//2 - 60, 20))

    #  Atualizar a tela
    pygame.display.flip()
    clock.tick(60)