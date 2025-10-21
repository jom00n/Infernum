import pygame
from pygame.locals import *
from sys import exit
from personagens import Personagens

class Botao:
    def __init__(self, nome_botao, x: int, y: int, frames, velocidade_animacao, indice, img_cursor = None, selecionado = False, personagem : Personagens = None, icone = None):
        self.lista_animacao = []
        self.nome_botao = nome_botao
        self.frames = frames
        self.indice_frame = 0
        self.update_time = pygame.time.get_ticks()
        if frames == 1:
            img = pygame.image.load(f"imagens/outros/botoes/{nome_botao}/{nome_botao}.png").convert_alpha()
            self.lista_animacao.append(img)
        else:
            for i in range(frames):
                img = pygame.image.load(f"imagens/outros/botoes/{nome_botao}/{nome_botao}{i+1}.png").convert_alpha()
                self.lista_animacao.append(img)
        self.imagem = self.lista_animacao[self.indice_frame]
        self.rect = self.imagem.get_rect()
        self.rect.topleft = (x, y)
        self.indice = indice
        self.img_cursor = img_cursor
        self.selecionado = selecionado
        self.personagem = personagem
        self.icone = icone
        self.velocidade_animacao = velocidade_animacao

    def update(self):
        intervalo = self.velocidade_animacao
        tempo_atual = pygame.time.get_ticks()

        #trocar frame se o intervalo for alcançado
        if tempo_atual - self.update_time > intervalo:
            self.update_time = tempo_atual
            self.indice_frame += 1
            if self.indice_frame >= self.frames:
                self.indice_frame = 0
            self.imagem = self.lista_animacao[self.indice_frame]

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)
        if self.icone:
            icone_rect = self.icone.get_rect(center=self.rect.center)
            tela.blit(self.icone, icone_rect)

    def clicado(self, indice):
        #clique do teclado
        if self.indice == indice:
            return True

    def desenha_cursor_por_indice(self, tela, indice):
        if self.indice == indice:
            tela.blit(self.img_cursor, (self.rect.x, self.rect.y))
            return True


    def altera_posicao(self, x, y):
        self.x = x
        self.y = y
        self.rect.topleft = (x, y)
        