import pygame
import personagens
import efeitos

class Ataques:
    def __init__(self, nome, forca: None, custo_mana, tipo, efeito):
        self.nome = nome
        self.custo_mana = custo_mana
        self.tipo = tipo  # Exemplo: 'suporte', 'debuff', 'ataque'
        self.efeito = efeito  # Exemplo: 'cura', 'aumenta_defesa', 'reduz_ataque'
        if tipo == 'ataque':
            self.dano = forca
        else:
            self.poder = forca  # Pode ser usado para aumentar stats ou aplicar efeitos
        

    def aplicar_acao(self, conjurador, alvos, efeito_toxico, efeito_veneno, efeito_garra, efeito_confusao, efeito_corte, efeito_reduz_defesa, efeito_aumenta_ataque, efeito_aumenta_defesa,
                     tela, desenha_batalha, painel, fundo, seta_atacando, inimigos, som_corte, som_garra, som_buff, som_toxico):
        
        #verifica se é possivel fazer o ataque
        if conjurador.alma < self.custo_mana:
            return False


        #reduz mana
        conjurador.alma -= self.custo_mana
        if conjurador.alma < 0:
            conjurador.alma = 0

        #aplica efeito
        if self.tipo == 'suporte':


            #cura
            som_buff.play()
            if self.efeito == 'cura':
                for alvo in alvos:
                    alvo.vida += self.poder
                    if alvo.vida > alvo.vida_maxima:
                        alvo.vida = alvo.vida_maxima

            #aumenta defesa
            elif self.efeito == 'aumenta_defesa':
                for alvo in alvos:
                    alvo.recebe_efeito({'tipo': 'aumenta_defesa', 'poder': self.poder, 'duracao': 2})
                    efeito_aumenta_defesa.rect.center = alvo.rect.center
                    efeito_aumenta_defesa.desenha(tela)
                    pygame.display.update()
                    pygame.time.delay(500)

            #aumenta ataque
            elif self.efeito == 'aumenta_ataque':
                for alvo in alvos:
                    alvo.recebe_efeito({'tipo': 'aumenta_ataque', 'poder': self.poder, 'duracao': 2})
                    efeito_aumenta_ataque.rect.center = alvo.rect.center
                    efeito_aumenta_ataque.desenha(tela)
                    pygame.display.update()
                    pygame.time.delay(500)
            pass
        elif self.tipo == 'debuff':

            #confusao
            if self.efeito == 'confusao':
                for alvo in alvos:
                    alvo.recebe_efeito({'tipo': 'confusao', 'duracao': 2})
                    efeito_confusao.rect.center = alvo.rect.center
                    while efeito_confusao.indice_frame < efeito_confusao.frames:
                        desenha_batalha(inimigos, painel, fundo, seta_atacando)
                        efeito_confusao.update()
                        efeito_confusao.desenha(tela)
                        pygame.display.update()
                    efeito_confusao.indice_frame = 0


            #intoxicacao
            elif self.efeito == 'intoxicacao':
                som_toxico.play()
                for alvo in alvos:
                    intoxicado = alvo.retorna_efeito_intoxicicacao()
                    if intoxicado == None:
                        alvo.recebe_efeito({'tipo': 'intoxicacao', 'poder': self.poder/2, 'duracao': 3, 'marcador': 0})
                        efeito_toxico.rect.center = alvo.rect.center
                        efeito_toxico.rect.y -= 40
                        efeito_toxico.desenha(tela)
                    else:
                        if intoxicado['marcador'] == 0:
                            intoxicado['marcador'] += 1
                            efeito_toxico.rect.center = alvo.rect.center
                            efeito_toxico.rect.y -= 40
                            efeito_toxico.desenha(tela)

                        elif intoxicado['marcador'] == 1:   #envenenado
                            intoxicado['marcador'] += 1
                            alvo.recebe_efeito({'tipo': 'veneno', 'poder': self.poder/2, 'duracao': 2 })
                            alvo.sob_efeitos.remove(intoxicado)
                            alvo.envenenado = 1
                            efeito_veneno.rect.center = alvo.rect.center
                            efeito_toxico.rect.y -= 40
                            efeito_veneno.desenha(tela)
                    pygame.display.update()
                    pygame.time.delay(500)
                        
                             
            #reduz ataque
            elif self.efeito == 'reduz_defesa':
                for alvo in alvos:
                    alvo.recebe_efeito({'tipo': 'reduz_defesa', 'poder': self.poder, 'duracao': 2})  
                    efeito_reduz_defesa.rect.center = alvo.rect.center
                    efeito_reduz_defesa.desenha(tela)
                    pygame.display.update()
                    pygame.time.delay(500)


            pass

        elif self.tipo == 'ataque':
        #Lógica para aplicar dano ao(s) alvo(s)
            if self.custo_mana > 0:
                #ataque que nao sao em area
                if self.efeito != 'area':    
                    for alvo in alvos:
                        alvo.vida -= conjurador.ataque+(self.dano/2) *(50/(50+alvo.defesa))
                        efeito_garra.garra_ou_corte(conjurador, alvo, efeito_garra, efeito_corte, tela, desenha_batalha, painel, fundo, seta_atacando, inimigos, som_garra, som_corte)

                else:
                    for alvo in alvos:
                        alvo.vida -= conjurador.ataque*(0.5) *(50/(50+alvo.defesa))
                        efeito_corte.garra_ou_corte(conjurador, alvo, efeito_garra, efeito_corte, tela, desenha_batalha, painel, fundo, seta_atacando, inimigos, som_garra, som_corte)


            else:
                for alvo in alvos:
                    alvo.vida -= conjurador.ataque *(50/(50+alvo.defesa))
                    efeito_garra.garra_ou_corte(conjurador, alvo, efeito_garra, efeito_corte, tela, desenha_batalha, painel, fundo, seta_atacando, inimigos, som_garra, som_corte)
                    
        if alvo.vida <= 0:
            alvo.vivo = False
        return False
    
    def explicacao_habilidade(self, conjurador, fonte, tela):
        explicacao2 = fonte.render(f"", False, 'white')
        explicacao3 = fonte.render(f"", False, 'white')
        if self.tipo == 'ataque':
            if self.efeito != 'area':
                if self.custo_mana == 0:
                    explicacao = fonte.render(f"Efetua ataque ao alvo. Dano: {conjurador.ataque}", False, 'white')
                    explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')    
                else:
                    explicacao = fonte.render(f"Efetua ataque ao alvo. Dano: {conjurador.ataque + self.dano/2}", False, 'white')
                    explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')  
            else:
                explicacao = fonte.render(f"Efetua ataque a todos os inimigos.", False, 'white')
                explicacao2 = fonte.render(f"Dano: {conjurador.ataque*0.7}", False, 'white')     
                explicacao3 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')
        elif self.tipo == 'suporte':
            if self.efeito == 'cura':
                explicacao = fonte.render(f"Cura o aliado alvo em {self.poder}.", False, 'white')
                explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')            
            elif self.efeito == 'aumenta_defesa':
                explicacao = fonte.render(f"Aumenta a defesa do aliado alvo em {self.poder}.", False, 'white')
                explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')
            elif self.efeito == 'aumenta_ataque':
                explicacao = fonte.render(f"Aumenta o ataque do aliado alvo em {self.poder}.", False, 'white')
                explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')
        elif self.tipo == 'debuff':
            if self.efeito == 'confusao':
                explicacao = fonte.render(f"Aplica confusão ao inimigo alvo.", False, 'white')
                explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')
            elif self.efeito == 'intoxicacao':
                explicacao = fonte.render(f"Aplica intoxicação ao inimigo alvo.", False, 'white')
                explicacao2 = fonte.render(f"Dano de intoxicação por stack: {self.poder/2}.", False, 'white')
                explicacao3 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')
            elif self.efeito == 'reduz_defesa':
                explicacao = fonte.render(f"Reduz a defesa do inimigo alvo em {self.poder}.", False, 'white')
                explicacao2 = fonte.render(f"Custo de Alma: {self.custo_mana}", False, 'white')
            
        tela.blit(explicacao, (140,620))
        tela.blit(explicacao2, (140,650))
        tela.blit(explicacao3, (140,680))



