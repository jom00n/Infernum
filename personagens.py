import pygame
from pygame.locals import *
from sys import exit
import ataques
import random

class Personagens():
    def __init__(self, x, y, nome, vida, ataque, defesa, velocidade, alma, frames, velocidade_animacao, inimigo_aliado, nome_jogo = None,habilidades = None, sob_efeitos = None):
        self.nome = nome
        self.vida_maxima = vida
        self.vida = vida
        self.ataque = ataque
        self.ataque_base = ataque
        self.defesa = defesa
        self.defesa_base = defesa
        self.velocidade = velocidade
        self.alma = alma
        self.alma_maxima = alma
        self.vivo = True
        self.lista_animacao = []
        self.frames = frames
        self.velocidade_animacao = velocidade_animacao
        self.indice_frame = 0
        self.update_time = pygame.time.get_ticks()
        self.x = x
        self.y = y
        if frames > 1:
            for i in range(frames):
                imagem = pygame.image.load(f"imagens/personagens/{self.nome}/parado/{self.nome}{i+1}.png")
                self.lista_animacao.append(imagem)
        else:
            imagem = pygame.image.load(f"imagens/personagens/{self.nome}/parado/{self.nome}.png")
            self.lista_animacao.append(imagem)
        self.imagem = self.lista_animacao[self.indice_frame]
        self.rect = self.imagem.get_rect()
        self.rect.center = (self.x, self.y)
        self.habilidades = habilidades  # Lista de habilidades ou ataques do personagem
        self.sob_efeitos = []
        if sob_efeitos != None:
            self.sob_efeitos = sob_efeitos
        self.inimigo_aliado = inimigo_aliado
        self.nome_jogo = nome_jogo
        self.envenenado = 0
        self.icone_efeitos = None


    def update(self):
        intervalo = self.velocidade_animacao
        tempo_atual = pygame.time.get_ticks()

        #trocar frame se o intervalo for alcançado
        if tempo_atual - self.update_time > intervalo and self.vivo == True:
            self.update_time = tempo_atual
            self.indice_frame += 1
            if self.indice_frame >= self.frames:
                self.indice_frame = 0
            self.imagem = self.lista_animacao[self.indice_frame]    

    def desenha_personagem(self, screen):
        screen.blit(self.imagem, self.rect)  


    def recebe_efeito(self, efeito):
        if not self.sob_efeitos:
            self.sob_efeitos = []
        if efeito not in self.sob_efeitos:
            self.sob_efeitos.append(efeito)
        else:
            for e in self.sob_efeitos:
                if e['tipo'] == efeito['tipo']:
                    e['duracao'] = efeito['duracao']  # Reinicia a duração do efeito
                    break
            

    def verifica_efeitos(self):

            for efeito in self.sob_efeitos[:]:
                #veneno
                if efeito['tipo'] == 'veneno':
                    efeito['duracao'] -= 1
                    if efeito['duracao'] <= 0:
                        self.sob_efeitos.remove(efeito)
                        self.envenenado = 0
                
                #intoxicicação
                elif efeito['tipo'] == 'intoxicacao':
                    if efeito['marcador'] == 0:
                        self.vida -= efeito['poder']
                    
                    elif efeito['marcador'] == 1:
                        self.vida -= efeito['poder'] * 2
                        efeito['duracao'] -= 1
                        if efeito['duracao'] <= 0:
                            self.sob_efeitos.remove(efeito)

                    elif efeito['marcador'] == 2:
                        #self.recebe_efeito({'tipo': 'veneno', 'poder': efeito['poder'], 'duracao': 2})
                        self.sob_efeitos.remove(efeito)
                
                #confusão
                elif efeito['tipo'] == 'confusao':
                    efeito['duracao'] -= 1
                    self.ataque = int(self.ataque * 0.8)  # Reduz o ataque em 20%
                    if random.randint(0, 1) < 0.5:
                        self.ataque = 0  # 50% de chance de falhar o ataque
                    if efeito['duracao'] <= 0:
                        self.ataque = self.ataque_base  # Restaura o ataque ao valor base
                        self.sob_efeitos.remove(efeito)
                
                #aumenta defesa
                elif efeito['tipo'] == 'aumenta_defesa':
                    self.defesa = self.defesa_base + efeito['poder']
                    efeito['duracao'] -= 1
                    if efeito['duracao'] <= 0:
                        self.defesa = self.defesa_base
                        self.sob_efeitos.remove(efeito)

                #aumenta ataque
                elif efeito['tipo'] == 'aumenta_ataque':
                    self.ataque = self.ataque_base * (1 + (efeito['poder']*2)/100)
                    efeito['duracao'] -= 1
                    if efeito['duracao'] <= 0:
                        self.ataque = self.ataque_base
                        self.sob_efeitos.remove(efeito)
                
                #reduz defesa
                elif efeito['tipo'] == 'reduz_defesa':
                    self.defesa = self.defesa_base * (1 - (efeito['poder']*2)/100)
                    efeito['duracao'] -= 1
                    if efeito['duracao'] <= 0:
                        self.defesa = self.defesa_base
                        self.sob_efeitos.remove(efeito)
            
            #regeneração de alma
            self.alma += 1
            if self.alma > self.alma_maxima:
                self.alma = self.alma_maxima

    def descricao_personagem(self, tela, fonte):
        barra_altura = 30
        barra_largura = 200
        razao1 = self.vida/self.vida_maxima
        razao2 = self.alma/self.alma_maxima
        
        #desenha barra de vida
        nome = fonte.render(f"{self.nome_jogo}:", False, 'white')
        tela.blit(nome, (630, 550))
        fim_nome = nome.get_rect(topleft=(630, 550))
        pygame.draw.rect(tela, 'gray', (620,600, barra_largura, barra_altura))
        pygame.draw.rect(tela, 'green', (620,600, barra_largura*razao1, barra_altura))
        vida = fonte.render(f"Vida: {int(self.vida)}/{self.vida_maxima}", False, 'white')
        tela.blit(vida, (630, 600))

        #desenha barra de alma
        pygame.draw.rect(tela, 'gray', (620,650, barra_largura, barra_altura))
        pygame.draw.rect(tela, 'blue', (620,650, barra_largura*razao2, barra_altura))
        alma = fonte.render(f"Alma: {int(self.alma)}/{self.alma_maxima}", False, 'white')
        tela.blit(alma, (630, 650))

        escudo = fonte.render(f"Escudo: {int(self.defesa)}/{self.defesa_base}", False, 'white')
        tela.blit(escudo, (630, 700))

        i = fim_nome.right + 10

        for efeito in self.sob_efeitos:
            if efeito['tipo'] == 'veneno':
                tela.blit(self.icone_efeitos['veneno'], (i, 550))
            elif efeito['tipo'] == 'intoxicacao':
                if efeito['marcador'] == 0:
                    tela.blit(self.icone_efeitos['intoxicacao'], (i, 550))
                else:
                    tela.blit(self.icone_efeitos['intoxicacao2'], (i, 550))
            elif efeito['tipo'] == 'confusao':
                tela.blit(self.icone_efeitos['confusao'], (i, 550))
            elif efeito['tipo'] == 'aumenta_defesa':
                tela.blit(self.icone_efeitos['aumenta_defesa'], (i, 550))
            elif efeito['tipo'] == 'aumenta_ataque':
                tela.blit(self.icone_efeitos['aumenta_ataque'], (i, 550))
            else:
                tela.blit(self.icone_efeitos['reduz_defesa'], (i, 550))
            i += 35
                



    def retorna_efeito_intoxicicacao(self):
        for efeito in self.sob_efeitos:
            if efeito['tipo'] == 'intoxicacao':
                return efeito
        else:
            return None


    def retorna_efeito_veneno(self):
        for efeito in self.sob_efeitos:
            if efeito['tipo'] == 'veneno':
                return efeito
            else:
                return None



    def recebe_dano_veneno(self, efeito_veneno, tela):
        efeito = self.retorna_efeito_veneno()
        if efeito != None:
            self.vida -= efeito['poder']
            efeito_veneno.rect.center = self.rect.center
            efeito_veneno.rect.y -= 40
            efeito_veneno.desenha(tela)
            pygame.display.update()
            pygame.time.delay(500)


    def revive(self):
        self.vida = self.vida_maxima
        self.vivo = True
        self.alma = self.alma_maxima
        self.defesa = self.defesa_base
        self.ataque = self.ataque_base


    def morrer(self):
        self.vivo = False