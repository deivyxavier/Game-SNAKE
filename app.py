
import pygame
import random
import sys

# ==========================================
# CONFIGURAÇÕES DO JOGO
# ==========================================

pygame.init()

LARGURA = 800
ALTURA = 600
TAMANHO = 20

COLUNAS = LARGURA // TAMANHO
LINHAS = ALTURA // TAMANHO

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Labirinto das Cobrinhas")

RELOGIO = pygame.time.Clock()

# Cores
FUNDO = (18, 24, 38)
GRADE = (29, 38, 55)
BRANCO = (255, 255, 255)
VERDE = (40, 220, 100)
VERMELHO = (255, 65, 65)
AZUL = (60, 150, 255)
AMARELO = (255, 210, 50)

CORES_COBRA = [
    (40, 220, 100),
    (60, 150, 255),
    (255, 100, 180),
    (255, 180, 50),
    (180, 100, 255),
    (50, 220, 220)
]

CORES_FRUTAS = [
    (255, 60, 60),
    (255, 160, 30),
    (255, 220, 40),
    (180, 70, 255),
    (60, 200, 255),
    (255, 100, 180)
]

# Fontes
FONTE_TITULO = pygame.font.SysFont("Arial", 38, bold=True)
FONTE_PLACAR = pygame.font.SysFont("Arial", 25, bold=True)
FONTE_NORMAL = pygame.font.SysFont("Arial", 20)
FONTE_FIM = pygame.font.SysFont("Arial", 48, bold=True)


# ==========================================
# FUNÇÕES
# ==========================================

def desenhar_texto(texto, fonte, cor, x, y):
    imagem = fonte.render(texto, True, cor)
    TELA.blit(imagem, (x, y))


def criar_fruta(cobra):
    while True:
        posicao = (
            random.randint(0, COLUNAS - 1),
            random.randint(0, LINHAS - 1)
        )

        if posicao not in cobra:
            return {
                "posicao": posicao,
                "cor": random.choice(CORES_FRUTAS),
                "tipo": random.randint(0, 2)
            }


def desenhar_grade():
    for x in range(0, LARGURA, TAMANHO):
        pygame.draw.line(TELA, GRADE, (x, 0), (x, ALTURA))

    for y in range(0, ALTURA, TAMANHO):
        pygame.draw.line(TELA, GRADE, (0, y), (LARGURA, y))


def desenhar_cobra(cobra, cor):
    for i, parte in enumerate(cobra):
        x = parte[0] * TAMANHO
        y = parte[1] * TAMANHO

        cor_parte = cor if i > 0 else tuple(
            min(255, c + 35) for c in cor
        )

        pygame.draw.rect(
            TELA,
            cor_parte,
            (x + 2, y + 2, TAMANHO - 4, TAMANHO - 4),
            border_radius=6
        )

        # Olhos da cabeça
        if i == 0:
            pygame.draw.circle(
                TELA, BRANCO, (x + 7, y + 7), 2
            )
            pygame.draw.circle(
                TELA, BRANCO, (x + 14, y + 7), 2
            )


def desenhar_fruta(fruta):
    x, y = fruta["posicao"]

    centro_x = x * TAMANHO + TAMANHO // 2
    centro_y = y * TAMANHO + TAMANHO // 2

    cor = fruta["cor"]

    if fruta["tipo"] == 0:
        pygame.draw.circle(
            TELA, cor, (centro_x, centro_y), 8
        )

    elif fruta["tipo"] == 1:
        pygame.draw.rect(
            TELA,
            cor,
            (centro_x - 8, centro_y - 8, 16, 16),
            border_radius=4
        )

    else:
        pontos = [
            (centro_x, centro_y - 10),
            (centro_x + 10, centro_y + 8),
            (centro_x - 10, centro_y + 8)
        ]

        pygame.draw.polygon(TELA, cor, pontos)

    # Folha da fruta
    pygame.draw.line(
        TELA,
        VERDE,
        (centro_x, centro_y - 7),
        (centro_x + 5, centro_y - 12),
        3
    )


def desenhar_placar(pontos):
    pygame.draw.rect(
        TELA, (30, 42, 65),
        (0, 0, LARGURA, 55)
    )

    desenhar_texto(
        "LABIRINTO DAS COBRINHAS",
        FONTE_NORMAL,
        BRANCO,
        15, 15
    )

    placar = FONTE_PLACAR.render(
        f"PLACAR: {pontos}", True, AMARELO
    )

    TELA.blit(
        placar,
        (LARGURA - placar.get_width() - 20, 12)
    )


def desenhar_botao(rect, texto, cor):
    pygame.draw.rect(
        TELA, cor, rect, border_radius=10
    )

    pygame.draw.rect(
        TELA, BRANCO, rect, 2, border_radius=10
    )

    imagem = FONTE_NORMAL.render(
        texto, True, BRANCO
    )

    TELA.blit(
        imagem,
        (
            rect.centerx - imagem.get_width() // 2,
            rect.centery - imagem.get_height() // 2
        )
    )


# ==========================================
# INICIALIZAÇÃO
# ==========================================

def reiniciar_jogo():
    cobra = [
        (10, 10),
        (9, 10),
        (8, 10)
    ]

    direcao = (1, 0)
    proxima_direcao = (1, 0)

    pontos = 0
    cor_cobra = CORES_COBRA[0]

    fruta = criar_fruta(cobra)

    game_over = False

    return (
        cobra,
        direcao,
        proxima_direcao,
        pontos,
        cor_cobra,
        fruta,
        game_over
    )


(
    cobra,
    direcao,
    proxima_direcao,
    pontos,
    cor_cobra,
    fruta,
    game_over
) = reiniciar_jogo()

indice_cor = 0

BOTAO_REINICIAR = pygame.Rect(
    280, 370, 240, 55
)

tempo_movimento = 130
ultimo_movimento = pygame.time.get_ticks()


# ==========================================
# LOOP PRINCIPAL
# ==========================================

executando = True

while executando:

    RELOGIO.tick(60)

    agora = pygame.time.get_ticks()

    # --------------------------------------
    # EVENTOS
    # --------------------------------------

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                executando = False

            # Reiniciar
            if evento.key == pygame.K_b:
                (
                    cobra,
                    direcao,
                    proxima_direcao,
                    pontos,
                    cor_cobra,
                    fruta,
                    game_over
                ) = reiniciar_jogo()

                indice_cor = 0
                ultimo_movimento = agora

            # Alterar cor
            if evento.key == pygame.K_a:
                indice_cor = (indice_cor + 1) % len(CORES_COBRA)
                cor_cobra = CORES_COBRA[indice_cor]

            # Movimentação
            if not game_over:

                if evento.key == pygame.K_UP:
                    if direcao != (0, 1):
                        proxima_direcao = (0, -1)

                elif evento.key == pygame.K_DOWN:
                    if direcao != (0, -1):
                        proxima_direcao = (0, 1)

                elif evento.key == pygame.K_LEFT:
                    if direcao != (1, 0):
                        proxima_direcao = (-1, 0)

                elif evento.key == pygame.K_RIGHT:
                    if direcao != (-1, 0):
                        proxima_direcao = (1, 0)

        # Clique no botão de reiniciar
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1 and game_over:

                if BOTAO_REINICIAR.collidepoint(evento.pos):

                    (
                        cobra,
                        direcao,
                        proxima_direcao,
                        pontos,
                        cor_cobra,
                        fruta,
                        game_over
                    ) = reiniciar_jogo()

                    indice_cor = 0
                    ultimo_movimento = agora

    # --------------------------------------
    # MOVIMENTAÇÃO DA COBRINHA
    # --------------------------------------

    if not game_over:

        if agora - ultimo_movimento >= tempo_movimento:

            ultimo_movimento = agora

            direcao = proxima_direcao

            cabeca_x, cabeca_y = cobra[0]

            nova_cabeca = (
                cabeca_x + direcao[0],
                cabeca_y + direcao[1]
            )

            # Verifica colisão com paredes
            if (
                nova_cabeca[0] < 0
                or nova_cabeca[0] >= COLUNAS
                or nova_cabeca[1] < 0
                or nova_cabeca[1] >= LINHAS
            ):
                game_over = True

            else:

                comeu = nova_cabeca == fruta["posicao"]

                # Permite avançar para a posição da cauda
                # quando ela vai se movimentar neste turno.
                corpo_verificado = cobra if comeu else cobra[:-1]

                if nova_cabeca in corpo_verificado:
                    game_over = True

                else:

                    cobra.insert(0, nova_cabeca)

                    if comeu:
                        pontos += 1
                        fruta = criar_fruta(cobra)

                    else:
                        cobra.pop()

    # --------------------------------------
    # DESENHO DA TELA
    # --------------------------------------

    TELA.fill(FUNDO)

    desenhar_grade()

    desenhar_placar(pontos)

    desenhar_fruta(fruta)

    desenhar_cobra(cobra, cor_cobra)

    # --------------------------------------
    # TELA DE FIM DE JOGO
    # --------------------------------------

    if game_over:

        # Fundo semitransparente
        sobreposicao = pygame.Surface(
            (LARGURA, ALTURA),
            pygame.SRCALPHA
        )

        sobreposicao.fill((0, 0, 0, 190))

        TELA.blit(sobreposicao, (0, 0))

        texto_fim = FONTE_FIM.render(
            "FIM DE JOGO!", True, VERMELHO
        )

        TELA.blit(
            texto_fim,
            (
                LARGURA // 2 - texto_fim.get_width() // 2,
                180
            )
        )

        texto_pontos = FONTE_PLACAR.render(
            f"Pontuação final: {pontos}",
            True,
            AMARELO
        )

        TELA.blit(
            texto_pontos,
            (
                LARGURA // 2 - texto_pontos.get_width() // 2,
                270
            )
        )

        desenhar_botao(
            BOTAO_REINICIAR,
            "REINICIAR JOGO",
            (35, 145, 80)
        )

        dica = FONTE_NORMAL.render(
            "Pressione B para reiniciar",
            True,
            BRANCO
        )

        TELA.blit(
            dica,
            (
                LARGURA // 2 - dica.get_width() // 2,
                450
            )
        )

    pygame.display.flip()


# ==========================================
# ENCERRAMENTO
# ==========================================

pygame.quit()
sys.exit()
