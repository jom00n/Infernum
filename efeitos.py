import pygame


class Efeito:
    def __init__(self, nome, x, y, frames, velocidade_animacao):
        self.nome = nome
        self.frames = frames
        self.velocidade_animacao = velocidade_animacao
        self.lista_animacao = []
        self.indice_frame = 0
        self.update_time = pygame.time.get_ticks()
        if frames > 1:
            for i in range(frames):
                img = pygame.image.load(f"imagens/outros/efeitos/{nome}{i+1}.png").convert_alpha()
                self.lista_animacao.append(img)

        else:
            img = pygame.image.load(f"imagens/outros/efeitos/{self.nome}.png")
            self.lista_animacao.append(img)
        self.imagem = self.lista_animacao[self.indice_frame]
        self.rect = self.imagem.get_rect()
        self.rect.topleft = (x, y)
    

    def update(self):
        intervalo = self.velocidade_animacao
        tempo_atual = pygame.time.get_ticks()

        #trocar frame se o intervalo for alcançado
        if tempo_atual - self.update_time > intervalo:
            self.update_time = tempo_atual
            if self.indice_frame >= self.frames:
                self.indice_frame = 0
            self.imagem = self.lista_animacao[self.indice_frame]
            self.indice_frame += 1

    def desenha(self, tela):
        tela.blit(self.imagem, self.rect)

    
    def garra_ou_corte(self, conjurador, alvo, efeito_garra, efeito_corte, tela, desenha_batalha, painel, fundo, seta_atacando, inimigos, som_garra, som_corte):
    #personagens que nao usam garra
        if conjurador.nome != 'dante' and conjurador.nome != 'amongus' and conjurador.nome != 'suporte':
            efeito_garra.rect.center = alvo.rect.center
            efeito_garra.rect.x += 20
            som_corte.play()
            while efeito_garra.indice_frame < efeito_garra.frames:
                desenha_batalha(inimigos, painel, fundo, seta_atacando)
                efeito_garra.update()
                efeito_garra.desenha(tela)
                pygame.display.update()
            efeito_garra.indice_frame = 0
            

        #personagens que cortam
        else:
            efeito_corte.rect.center = alvo.rect.center
            efeito_corte.rect.x += 40
            efeito_corte.rect.y += 60
            som_garra.play()
            while efeito_corte.indice_frame < efeito_corte.frames:
                desenha_batalha(inimigos, painel, fundo, seta_atacando)
                efeito_corte.update()
                efeito_corte.desenha(tela)
                pygame.display.update()
            efeito_corte.indice_frame = 0
        
