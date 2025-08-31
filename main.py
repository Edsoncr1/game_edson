import pygame
import sys
import random

# Inicializar pygame
pygame.init()

# Tela
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Jogo Demo")

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# Carregar imagem do jogador
player_img = pygame.image.load("assets/jogador.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (50, 50))

# Carregar imagem do inimigo
inimigo_img = pygame.image.load("assets/inimigo.png").convert_alpha()
inimigo_img = pygame.transform.scale(inimigo_img, (80, 80))

# Jogador
jogador = pygame.Rect(
    (LARGURA - player_img.get_width()) // 2,
    ALTURA - player_img.get_height() - 10,
    player_img.get_width(),
    player_img.get_height()
)
velocidade = 5

# Inimigos
INIMIGO_LADO = 50
inimigos = []
SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_EVENT, 1000)
velocidade_inimigo = 6  # pixels por frame

# Pontuação
pontuacao = 0
game_over = False

# Clock
clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 36)

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == SPAWN_EVENT and not game_over:
            x = random.randint(0, LARGURA - INIMIGO_LADO)
            inimigos.append(pygame.Rect(x, -INIMIGO_LADO, INIMIGO_LADO, INIMIGO_LADO))
        if evento.type == pygame.KEYDOWN and game_over:
            if evento.key == pygame.K_r:  # Reiniciar
                jogador.x = (LARGURA - player_img.get_width()) // 2
                jogador.y = ALTURA - player_img.get_height() - 10
                inimigos.clear()
                pontuacao = 0
                game_over = False
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    if not game_over:
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_UP]:
            jogador.y -= velocidade
        if teclas[pygame.K_DOWN]:
            jogador.y += velocidade
        if teclas[pygame.K_LEFT]:
            jogador.x -= velocidade
        if teclas[pygame.K_RIGHT]:
            jogador.x += velocidade

        jogador.x = max(0, min(LARGURA - jogador.width, jogador.x))
        jogador.y = max(0, min(ALTURA - jogador.height, jogador.y))

        for inimigo in inimigos:
            inimigo.y += velocidade_inimigo
        inimigos = [i for i in inimigos if i.y < ALTURA]

        for inimigo in inimigos:
            if jogador.colliderect(inimigo):
                game_over = True
                break

        pontuacao += 1

    # Desenhar
    tela.fill(BRANCO)
    tela.blit(player_img, (jogador.x, jogador.y))
    for inimigo in inimigos:
        tela.blit(inimigo_img, (inimigo.x, inimigo.y))  # desenhar imagem do inimigo

    texto = fonte.render(f"Pontuação: {pontuacao}", True, PRETO)
    tela.blit(texto, (10, 10))

    if game_over:
        texto_game_over = fonte.render("GAME OVER! Pressione R para reiniciar", True, (200, 30, 30))
        rect = texto_game_over.get_rect(center=(LARGURA//2, ALTURA//2))
        tela.blit(texto_game_over, rect)

    pygame.display.flip()
    clock.tick(60)
