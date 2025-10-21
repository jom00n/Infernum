import pygame
from pygame.locals import *
from sys import exit
import personagens
import botao
import pequena_lore
import ataques
import random
import efeitos


###logica de ataque
###posicao dos inimigos!!!!!!!!!!!
###animacao de dano!!!!!!!!!
###icones de condiçoes!!!!!!!!!!
##custo intoxicaçao
##dano de veneno


def define_posicoes_personagens():
    for i, personagem in enumerate(personagens_selecionados):
        personagem.x = posicoes[i][0]
        personagem.y = posicoes[i][1]
        personagem.rect.center = (personagem.x, personagem.y)

def dante_estatisticas():
    nome = fonte_titulo.render("Dante", True, branco)
    tela.blit(nome, (480, 50))
    vida = fonte_texto.render(f"Vida: {dante.vida}", True, verde)
    tela.blit(vida, (270, 150))
    ataque = fonte_texto.render(f"Ataque: {dante.ataque}", True, vermelho)
    tela.blit(ataque, (270, 200))
    defesa = fonte_texto.render(f"Defesa: {dante.defesa}", True, azul)
    tela.blit(defesa, (270, 250))
    velocidade = fonte_texto.render(f"Alma: {dante.alma}", True, branco)
    tela.blit(velocidade, (270, 300))
    lore = fonte_texto.render("Lore:", True, laranja)
    tela.blit(lore, (270, 350))
    texto_lore = pequena_lore.dante_lore()
    for i, linha in enumerate(texto_lore):
        linha_renderizada = fonte_texto_pequeno.render(linha, True, laranja)
        tela.blit(linha_renderizada, (270, 380 + i * 30))       

def suporte_estatisticas():
    nome = fonte_titulo.render("Shard", True, branco)
    tela.blit(nome, (480, 50))
    vida = fonte_texto.render(f"Vida: {suporte.vida}", True, verde)
    tela.blit(vida, (270, 150))
    ataque = fonte_texto.render(f"Ataque: {suporte.ataque}", True, vermelho)
    tela.blit(ataque, (270, 200))
    defesa = fonte_texto.render(f"Defesa: {suporte.defesa}", True, azul)
    tela.blit(defesa, (270, 250))
    velocidade = fonte_texto.render(f"Alma: {suporte.alma}", True, branco)
    tela.blit(velocidade, (270, 300))
    lore = fonte_texto.render("Lore:", True, laranja)
    tela.blit(lore, (270, 350))
    texto_lore = pequena_lore.suporte_lore()
    for i, linha in enumerate(texto_lore):
        linha_renderizada = fonte_texto_pequeno.render(linha, True, laranja)
        tela.blit(linha_renderizada, (270, 380 + i * 30))

def debuff_estatisticas():
    nome = fonte_titulo.render("Haze", True, branco)
    tela.blit(nome, (480, 50))
    vida = fonte_texto.render(f"Vida: {debuff.vida}", True, verde)
    tela.blit(vida, (270, 150))
    ataque = fonte_texto.render(f"Ataque: {debuff.ataque}", True, vermelho)
    tela.blit(ataque, (270, 200))
    defesa = fonte_texto.render(f"Defesa: {debuff.defesa}", True, azul)
    tela.blit(defesa, (270, 250))
    velocidade = fonte_texto.render(f"Alma: {debuff.alma}", True, branco)
    tela.blit(velocidade, (270, 300))
    lore = fonte_texto.render("Lore:", True, laranja)
    tela.blit(lore, (270, 350))
    texto_lore = pequena_lore.debuff_lore()
    for i, linha in enumerate(texto_lore):
        linha_renderizada = fonte_texto_pequeno.render(linha, True, laranja)
        tela.blit(linha_renderizada, (270, 380 + i * 30))       

def amongus_estatisticas():
    nome = fonte_titulo.render("Amongus", True, branco)
    tela.blit(nome, (480, 50))
    vida = fonte_texto.render(f"Vida: {amongus.vida}", True, verde)
    tela.blit(vida, (270, 150))
    ataque = fonte_texto.render(f"Ataque: {amongus.ataque}", True, vermelho)
    tela.blit(ataque, (270, 200))
    defesa = fonte_texto.render(f"Defesa: {amongus.defesa}", True, azul)
    tela.blit(defesa, (270, 250))
    velocidade = fonte_texto.render(f"Alma: {amongus.alma}", True, branco)
    tela.blit(velocidade, (270, 300))
    lore = fonte_texto.render("Lore:", True, laranja)
    tela.blit(lore, (270, 350))
    texto_lore = pequena_lore.amongus_lore()
    for i, linha in enumerate(texto_lore):
        linha_renderizada = fonte_texto_pequeno.render(linha, True, laranja)
        tela.blit(linha_renderizada, (270, 380 + i * 30))
 
    #menu de selecao de personagem

def selecao_personagem():

    fundo_selecao = pygame.image.load("imagens/fundo/fundo_selecao.png").convert_alpha()
    fundo_preto = pygame.image.load("imagens/fundo/fundo_preto_selecao.png").convert_alpha()
    indice = 1
    selecionando = True
    amongus = "foioazul"
    qtd_botoes = 4
    index_amongus = 0
    inimigos = []
    inimigos.append(inimigo3)
    inimigos.append(inimigo1)
    inimigos.append(inimigo2)
    while selecionando:
        clock.tick(fps)
        pressionou = False
        tela.blit(fundo_selecao, (0, 0))
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            #logica da selecao de personagem
            if event.type == pygame.KEYDOWN:

                # desbloqueio do personagem secreto
                if qtd_botoes == 4:
                    letra_esperada = amongus[index_amongus]
                    if event.unicode == letra_esperada:
                        index_amongus += 1
                        if index_amongus == len(amongus):
                            botoes_personagens.append(bt_amongus)
                            som_amongus.play()
                            index_amongus = 0
                            qtd_botoes += 1
                            bt_iniciar.indice = 5
                
                # mudança de posição do cursor
                if event.key == pygame.K_RIGHT:
                    indice += 1
                if event.key == pygame.K_LEFT:
                    indice -= 1
                if event.key == pygame.K_DOWN:
                    indice += 1
                if event.key == pygame.K_UP:
                    indice -= 1

                # seleção do botão
                if event.key == pygame.K_z:
                    som_selecionado.play()
                    pressionou = True
                
                #volta pro titulo
                if event.key == pygame.K_ESCAPE:
                    return


        #selecionou o personagem
        if pressionou:
            for botao in botoes_personagens:
                if botao.clicado(indice):
                    #selecionou iniciar
                    if botao.nome_botao == "botao_iniciar":
                        if len(personagens_selecionados) > 1 :
                            pressionou = False
                            botao.selecionado = False
                            selecionando = False
                            define_posicoes_personagens()
                            pygame.mixer.music.load(msc_luta)
                            pygame.mixer.music.set_volume(0.3)
                            pygame.mixer.music.play(-1)
                            historia_part1()
                            #primeira batalha
                            venceu = batalha(inimigos)
                            pygame.mixer.music.fadeout(1000)
                            pygame.mixer.music.load(msc_leitura)

                            if venceu:
                                venceu = False
                                inimigos.append(plato)
                                pygame.mixer.music.play(-1)
                                acertou = historia_part2()
                                #segunda batalha
                                pygame.mixer.music.fadeout(1000)
                                pygame.mixer.music.load(msc_luta)
                                pygame.mixer.music.play(-1)
                                if dificuldade:
                                    for personagen in personagens_selecionados:
                                        personagen.revive()
                                venceu = batalha(inimigos)
                                if venceu:
                                    pygame.mixer.music.fadeout(1000)
                                    pygame.mixer.music.load(msc_leitura)
                                    pygame.mixer.music.play(-1)
                                    if dificuldade:
                                        for personagen in personagens_selecionados:
                                            personagen.revive()
                                    venceu = False
                                    if acertou:
                                        personagens_selecionados.append(plato_aliado)
                                        plato_aliado.x = posicoes[2][0]
                                        plato_aliado.y = posicoes[2][1]
                                        plato_aliado.rect.center = (plato_aliado.x, plato_aliado.y)
                                        historia_part3bom()
                                    else:
                                        historia_part3ruim()
                                    inimigos.append(boss)
                                    #boss final
                                    pygame.mixer.music.fadeout(1000)
                                    pygame.mixer.music.load(msc_luta)
                                    pygame.mixer.music.play(-1)
                                    if dificuldade:
                                        for personagen in personagens_selecionados:
                                            personagen.revive()                                    
                                    venceu = batalha(inimigos)
                                    pygame.mixer.music.fadeout(1000)

                                    if venceu:
                                        pygame.mixer.music.load(msc_final)
                                        pygame.mixer.music.play(-1)
                                        historia_part_final()
                                    fim_de_jogo(venceu)

                                else:
                                    fim_de_jogo(venceu)
                            else:
                                fim_de_jogo(venceu)
                        
                                        

                    #selecionou personagem
                    elif botao.selecionado == False:
                        if len(personagens_selecionados) < 3:
                            botao.selecionado = True
                            botao.imagem = pygame.image.load(f"imagens/outros/botoes/botao_selecao/botao_selecao_premido.png").convert_alpha()
                            personagens_selecionados.append(botao.personagem)
                    
                    #deselecionou personagem
                    else:
                        botao.selecionado = False
                        botao.imagem = pygame.image.load(f"imagens/outros/botoes/botao_selecao/botao_selecao.png").convert_alpha()
                        personagens_selecionados.remove(botao.personagem)


            # Correcao do Indice
        if indice < 1:
            indice = qtd_botoes
        elif indice > qtd_botoes:
            indice = 1

        for botao in botoes_personagens:
        #verificar se esta no botao de clicar
            if botao.nome_botao == "botao_iniciar":
                if botao.indice == indice:
                    botao.imagem = img_bt_iniciar_premido
                else:
                    botao.imagem = img_bt_iniciar
                botao.desenhar(tela)   
                continue

            #desenha estatisticas do personagem selecionado
            elif botao.personagem.nome == "dante":
                if botao.indice == indice:
                    tela.blit(fundo_preto, (250, 0))
                    dante_estatisticas()
            elif botao.personagem.nome == "suporte":
                if botao.indice == indice:
                    tela.blit(fundo_preto, (250, 0))
                    suporte_estatisticas()
            elif botao.personagem.nome == "debuff":
                if botao.indice == indice:
                    tela.blit(fundo_preto, (250, 0))
                    debuff_estatisticas()
            elif botao.personagem.nome == "amongus":
                if botao.indice == indice:
                    tela.blit(fundo_preto, (250, 0))
                    amongus_estatisticas()

            botao.desenhar(tela)
            botao.desenha_cursor_por_indice(tela, indice)


        pygame.display.update()
   
def fim_de_jogo(venceu):    
    dante.revive()
    suporte.revive()
    debuff.revive()
    amongus.revive()
    plato.revive()
    plato_aliado.revive()
    inimigo1.revive()
    inimigo2.revive()
    inimigo3.revive()
    boss.revive()
    botoes_personagens.remove(bt_amongus)
    bt_iniciar.indice = 4
    pygame.mixer.music.fadeout(1000)
    pygame.mixer.sc_menu = pygame.mixer.music.load(msc_menu)
    personagens_selecionados.clear()
    for bt in botoes_personagens:
        if bt.selecionado == True:
            bt.selecionado = False
            bt.imagem = pygame.image.load(f"imagens/outros/botoes/botao_selecao/botao_selecao.png").convert_alpha()
    if venceu:
        return
    else:
        tela.blit(fundo_morte, (0, 0))
        texto = fonte_texto.render("Aperte Z para tentar novamente", False, branco)
        tela.blit(texto, (600, 700))
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_z:
                        return

            pygame.display.update()

def ataque_inimigo(inimigo : personagens, inimigos, fundo, painel):
    ataques = list(inimigo.habilidades)
    while True:
        indice = random.randint(0, len(ataques)-1)
        ataque = ataques[indice]
        if ataque.custo_mana <= inimigo.alma:
            if inimigo.ataque == 0:
                aviso = fonte_texto.render(f"{inimigo.nome_jogo} foi confundido", False, 'white')
            elif ataque.efeito != 'area':
                alvo = [personagens_selecionados[random.randint(0, len(personagens_selecionados)-1)]]
                ataque.aplicar_acao(inimigo, alvo, efeito_toxico, efeito_veneno, efeito_garra, efeito_confuso, 
                efeito_corte, efeito_reduz_defesa, efeito_mais_ataque, efeito_mais_defesa, tela,
                desenha_batalha1, painel, fundo, seta_atacando, inimigos , som_garra,  som_corte, som_buff, som_toxico)
                aviso = fonte_texto.render(f"{inimigo.nome_jogo} usou {ataque.nome} em {alvo[0].nome_jogo}.", 0, branco)

            else:
                alvos = personagens_selecionados
                ataque.aplicar_acao(inimigo, alvos, efeito_toxico, efeito_veneno, efeito_garra, efeito_confuso,
                efeito_corte, efeito_reduz_defesa, efeito_mais_ataque, efeito_mais_defesa, tela,
                desenha_batalha1, painel, fundo, seta_atacando, inimigos, som_garra,  som_corte, som_buff, som_toxico)
                aviso = fonte_texto.render(f"{inimigo.nome_jogo} está atacando a todos.", 0, branco)

            aviso.get_rect(center=(pygame.display.get_window_size()[0]/2, coordenadas_escrita[1]+25))
            tela.blit(aviso, (coordenadas_escrita[0]-80, coordenadas_escrita[1]+25))
            break
        else:
            ataques.pop(indice)

def desenha_batalha1(inimigos, painel, fundo, seta_atacando):
    tela.blit(fundo, (0, 0))
    tela.blit(painel, (0, 512))
    seta_atacando.desenhar(tela)
    for personagem in personagens_selecionados:
        personagem.update()
        personagem.desenha_personagem(tela)

     
    for inimigo in inimigos:
        #se pelo menos um personagem estiver morto, o sprite do inimigo muda
        inimigo.update()
        inimigo.desenha_personagem(tela)

def personagens_mortos(personagens_vivos, inimigos, fundo_limbo, painel, seta_atacando):
    for personagem in personagens_vivos:
        if int(personagem.vida) <= 0:
            personagem.vivo = False    
            if personagem in personagens_selecionados:
                personagens_selecionados.remove(personagem)
            elif personagem in inimigos:
                inimigos.remove(personagem)
            personagens_vivos.remove(personagem)
            som_morte.play()
            desenha_batalha1(inimigos, painel, fundo_limbo, seta_atacando)
            pygame.display.update()
       
def seleciona_alvo(grupo_morto, alvos, painel, fundo, seta_atacando, seta_alvo, atacante, ataque, inimigos_alvo: None):

    indice_alvo = 0
    pressionou = False

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    indice_alvo += 1
                if event.key == pygame.K_LEFT:
                    indice_alvo -= 1
                if event.key == pygame.K_z:
                    pressionou = True
                if event.key == pygame.K_ESCAPE:
                    return None

            if pressionou:
                return alvos[indice_alvo]

        if indice_alvo > len(alvos)-1:
            indice_alvo = 0
        elif indice_alvo < 0:
            indice_alvo = len(alvos)-1

        seta_alvo.altera_posicao(alvos[indice_alvo].x-20, alvos[indice_alvo].y-150)
        if inimigos_alvo != None:
            desenha_batalha1(inimigos_alvo, painel, fundo, seta_atacando)
        else:
            desenha_batalha1(alvos, painel, fundo, seta_atacando)
        alvos[indice_alvo].descricao_personagem(tela, fonte_texto)
        seta_alvo.desenhar(tela)
        ataque.explicacao_habilidade(atacante, fonte_texto, tela)
        pygame.display.update()
        
    
    #seleciona
    #desenha

def batalha(inimigos):

    #desenha fundo e painel
    fundo_limbo = pygame.image.load("imagens/fundo/fundo_limbo.png").convert_alpha()
    painel = pygame.image.load("imagens/outros/painel/fundo_painel.png").convert_alpha()
    
    indice = 1
    pressionou = False
    alvo = None

    #inimigos

    grupo_morto = False

    #decide a ordem dos ataques
    ordenar_personagens = personagens_selecionados + inimigos
    ordem_ataque = sorted(ordenar_personagens, key=lambda personagem: personagem.velocidade, reverse=True)
    indice_atacante = 0

    batalhando = True
    while batalhando:
        clock.tick(fps)

        personagens_mortos(ordem_ataque, inimigos, fundo_limbo, painel, seta_atacando)
        if indice_atacante > len(ordem_ataque)-1:
            indice_atacante = 0
        
        if(len(inimigos) == 0):
            batalhando = False
            return 1
            break
        elif(len(personagens_selecionados) == 0):
            batalhando = False
            return 0
            break
        
        seta_atacando.altera_posicao(ordem_ataque[indice_atacante].x-20, ordem_ataque[indice_atacante].y-150)

        ##inimigos atacam##
        if(ordem_ataque[indice_atacante].inimigo_aliado == 0):
            desenha_batalha1( inimigos, painel, fundo_limbo, seta_atacando)
            ataque_inimigo(ordem_ataque[indice_atacante], inimigos, fundo_limbo, painel)
            pygame.display.update()
            pygame.time.delay(1000)
            indice_atacante+=1
            if indice_atacante > len(ordem_ataque)-1:
                indice_atacante = 0           
            if ordem_ataque[indice_atacante].vivo:
                ordem_ataque[indice_atacante].verifica_efeitos()
            for personagem in ordem_ataque:
                if personagem.vivo and personagem.envenenado == 1:
                    personagem.recebe_dano_veneno(efeito_veneno, tela)
        
        ##personagens jogaveis atacam##
        else:
            seta_atacando.desenhar(tela)
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        indice += 1
                    if event.key == pygame.K_LEFT:
                        indice -= 1
                    if event.key == pygame.K_DOWN:
                        indice += 2
                    if event.key == pygame.K_UP:
                        indice -= 2
                    if event.key == pygame.K_z:
                        pressionou = True

            #verifica se há mana para realizar o ataque
            if pressionou and ordem_ataque[indice_atacante].habilidades[indice-1].custo_mana > ordem_ataque[indice_atacante].alma:
                pressionou = False

            ataque_bem_sucedido = False
            if pressionou:
                for botao in botoes_ataque:
                    if botao.clicado(indice):
                        ataque = ordem_ataque[indice_atacante].habilidades[indice-1]
                        if(ataque.efeito != 'area'):
                            if ataque.tipo == 'suporte':
                                alvo = [seleciona_alvo(grupo_morto, personagens_selecionados, painel, fundo_limbo, seta_atacando, seta_alvo, ordem_ataque[indice_atacante], ataque, inimigos)]  
                            else:
                                alvo = [seleciona_alvo(grupo_morto, inimigos, painel, fundo_limbo, seta_atacando, seta_alvo, ordem_ataque[indice_atacante], ataque, None)]
                            
                            if alvo[0] is None:
                                #jogador apertor esc, nao quer usar o ataque
                                pressionou = False
                                break

                            ataque.aplicar_acao(ordem_ataque[indice_atacante], alvo, efeito_toxico, efeito_veneno, efeito_garra, 
                            efeito_confuso, efeito_corte, efeito_reduz_defesa, efeito_mais_ataque, efeito_mais_defesa, tela,
                            desenha_batalha1, painel, fundo_limbo, seta_atacando, inimigos,som_garra, som_corte, som_buff, som_toxico)
                            ataque_bem_sucedido = True

                        else:
                            alvo = [seleciona_alvo(grupo_morto, inimigos, painel, fundo_limbo, seta_atacando, seta_alvo, ordem_ataque[indice_atacante], ataque, None)]
                            if alvo[0] is None:
                                #jogador apertor esc, nao quer usar o ataque
                                pressionou = False
                                break
                            ataque.aplicar_acao(ordem_ataque[indice_atacante], inimigos, efeito_toxico, efeito_veneno, efeito_garra, efeito_confuso, efeito_corte, 
                            efeito_reduz_defesa, efeito_mais_ataque, efeito_mais_defesa, tela, desenha_batalha1, painel, fundo_limbo, seta_atacando, 
                            inimigos, som_garra, som_corte, som_buff, som_toxico)
                            ataque_bem_sucedido = True
                        
                        if ataque_bem_sucedido:
                            break
                        

                if ataque_bem_sucedido:
                    pressionou = False
                    indice_atacante+=1
                    if indice_atacante > len(ordem_ataque)-1:
                        indice_atacante = 0
                    if ordem_ataque[indice_atacante].vivo:
                        ordem_ataque[indice_atacante].verifica_efeitos()
                    for personagem in ordem_ataque:
                        if personagem.vivo and personagem.envenenado == 1:
                            personagem.recebe_dano_veneno(efeito_veneno, tela)


            if indice > len(ordem_ataque[indice_atacante].habilidades):
                indice = 1
            elif indice < 1:
                indice = len(ordem_ataque[indice_atacante].habilidades)


            #desenhas personagens selecionados
            desenha_batalha1( inimigos, painel, fundo_limbo, seta_atacando)
            ordem_ataque[indice_atacante].descricao_personagem(tela, fonte_texto)
            for botao in botoes_ataque:

                if not botao.desenha_cursor_por_indice(tela, indice):
                    botao.update()
                    botao.desenhar(tela)

                #nomes dos ataques nos botoes
                if botao.indice > 0 and botao.indice <= len(ordem_ataque[indice_atacante].habilidades):
                    nome_ataque = fonte_texto.render(ordem_ataque[indice_atacante].habilidades[botao.indice-1].nome, True, branco)
                    rect = nome_ataque.get_rect(center=botao.rect.center)
                    tela.blit(nome_ataque, rect)        

        #atualiza
        pygame.display.update()   

def informacoes_jogo():
    while True:
        inst = fonte_titulo.render("Instruções!", False, 'white')
        tela.blit(inst, (200, 100))
        i_toxico = fonte_texto.render("- O efeito de intoxicação pode ter até 2 acumulos, e dura 3 rodadas! icone ->", False, 'white')
        tela.blit(i_toxico, (80, 250))
        rect = i_toxico.get_rect(topleft=(80,250))
        tela.blit(icone_toxico, (rect.right + 5, 250))

        i_veneno = fonte_texto.render("- O efeito de veneno não pode ser lançado, ele é a consequência de 3 acumulos", False, 'white')
        i_veneno2 = fonte_texto.render("de intoxicação! Além disso, o dano é aplicado cada vez que alguém joga. icone ->", False, 'white')
        tela.blit(i_veneno, (80, 300))
        tela.blit(i_veneno2, (80, 330))
        rect = i_veneno2.get_rect(topleft=(80,330))
        tela.blit(icone_veneno, (rect.right + 5, 330))

        i_confusao = fonte_texto.render("- Confusão gera uma chance de 50% de falha no proximo ataque,", False, 'white')
        i_confusao2 = fonte_texto.render(" e mesmo que o ataque não falhe, o afetado terá o dano reduzido em 20%. icone -> ", False, 'white')
        tela.blit(i_confusao, (80, 380))
        tela.blit(i_confusao2, (80, 410))
        rect = i_confusao2.get_rect(topleft=(80,410))
        tela.blit(icone_confuso, (rect.right + 5, 410))
        i_confirm = fonte_texto.render("*Na dificuldade dificil, seus personagens não se curam a cada combate.", False, 'black')
        i_confirm2 = fonte_texto.render("A dificuldade normal é a padrão, caso o jogador não selecione uma.", False, 'black')
        
        tela.blit(i_confirm, (80, 460))
        tela.blit(i_confirm2, (80, 490))
        sair = fonte_texto.render("Aperte ESC para sair" , False, 'white')
        tela.blit(sair, (200, 700))


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

        pygame.display.update()

def historia_part1():
    tela.blit(fundo_hst, (0,0))
    texto1 = fonte_texto.render("Após chegar ao Inferno, Dante teve que lidar com muitos desafios,", False, 'white')
    texto2 = fonte_texto.render("desde criaturas bizarras até sua própria mente tentando pregar-lhe peças.", False, 'white')
    texto3 = fonte_texto.render(" Muitos dias se passaram, e ele fez companheiros de grande valor que agora", False, 'white')
    texto32 = fonte_texto.render(" o ajudam em sua caminhada.", False, 'white')
    texto4 = fonte_texto.render("No entanto, de repente, os inimigos passaram a ficar mais ferozes e famintos por sua alma.", False, 'white')
    texto5 = fonte_texto.render(" E embora ele não saiba o motivo dessa mudança, ele sente que algo não está certo.", False, 'white')
    texto6 = fonte_texto.render("Mas o que é certo, quando se está no Inferno?", False, 'red')
    texto7 = fonte_texto.render("Nesse exato momento, Dante se encontra em uma de suas batalhas mais desafiadoras.", False, 'white')
    texto8 = fonte_texto.render("Aperte Z para continuar", False,'white')
    tela.blit(texto1, (20,100))
    tela.blit(texto2, (20,150))
    tela.blit(texto3, (20,200))
    tela.blit(texto32, (20,250))
    tela.blit(texto4, (20,300))
    tela.blit(texto5, (20,350))
    tela.blit(texto6, (20,400))
    tela.blit(texto7, (20,450))
    tela.blit(texto8, (700,700))


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    return
        pygame.display.update()

def historia_part2():
    tela.blit(fundo_hst, (0,0))
    texto1 = fonte_texto.render("Após a árdua batalha, nossos heróis foram contemplados com a vitória.", False, 'white')
    texto2 = fonte_texto.render("Cansados tanto física quanto mentalmente, montaram acampamento em uma", False, 'white')
    texto3 = fonte_texto.render("área mais quieta e vazia das florestas intermináveis do Limbo.", False, 'white')
    texto4 = fonte_texto.render("Embora Dante tenha se perguntado o motivo daquele lugar estar tão vazio, livre das", False, 'white')
    texto5 = fonte_texto.render("aberrações sombrias que habitavam todo o lugar, ele estava cansado demais para", False, 'white')
    texto6 = fonte_texto.render("fazer algo a respeito.", False, 'white')
    texto7 = fonte_texto.render("Algum tempo de descanso depois, um som é ouvido no meio das árvores, imponente e", False, 'white')
    texto8 = fonte_texto.render("rochoso. Movido pela apreensão gerada por tal barulho, já que no limbo", False, 'white')
    texto9 = fonte_texto.render("as almas atormentadas não produzem som, Nossos Heróis ficam alertas e prontos para dar", False, 'white')
    texto10 = fonte_texto.render("fim ao que viesse...", False, 'white')
    texto11 = fonte_texto.render("Aperte Z para continuar", False,'white')


    tela.blit(texto1, (20,100))
    tela.blit(texto2, (20,150))
    tela.blit(texto3, (20,200))
    tela.blit(texto4, (20,250))
    tela.blit(texto5, (20,300))
    tela.blit(texto6, (20,350))
    tela.blit(texto7, (20,400))
    tela.blit(texto8, (20,450))
    tela.blit(texto9, (20,500))
    tela.blit(texto10, (20,550))
    tela.blit(texto11, (700,700))


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    if len(personagens_selecionados)<= 2:
                       return historia_part2bom()
                    return historia_parte2ruim()
                    
        pygame.display.update()

def historia_part2bom():
    tela.blit(fundo_hst, (0,0))

    texto = fonte_texto.render("A criatura os deixou sem palavras: era uma cabeça de pedra, gigante. Embora", False,'white')
    texto2 = fonte_texto.render("imponente e assustador, ele não os atacou, e de sua boca saiu uma voz tão grave que", False, 'white')
    texto3 = fonte_texto.render("fez as árvores ao redor balançarem.", False, 'white')
    texto4 = fonte_texto.render('"O bom juiz não deve ser jovem, mas ancião, alguém que aprendeu tarde o que é a', False, 'white')
    texto5 = fonte_texto.render("injustiça, sem tê-la sentido como experiência pessoal e ínsita na sua alma;", False, 'white')
    texto6 = fonte_texto.render('mas por tê-la estudado, como uma qualidade alheia, nas almas alheias."', False, 'white')
    texto7 = fonte_texto.render("Diz a criatura, e logo em seguida questiona:", False,'white')
    texto8 = fonte_texto.render("— QUEM SOU EU?", False, 'white')
    texto9 = fonte_texto.render("Aperte Z para selecionar", False,'white')
    fonte10 = fonte_texto.render("Nosso heroi responde a criatura, mas o combate parece inevitavel!", False, 'white')

    tela.blit(texto, (20,70))
    tela.blit(texto2, (20,120))
    tela.blit(texto3, (20,170))
    tela.blit(texto4, (20,220))
    tela.blit(texto5, (20,270))
    tela.blit(texto6, (20,320))
    tela.blit(texto7, (20,370))
    tela.blit(texto8, (20,420))
    tela.blit(texto9, (700,720))
    tela.blit(fonte10, (20,680))

    indice_botao = 1
    bt = [bt_platao1, bt_platao2, bt_platao3, bt_platao4]
    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    indice_botao += 1
                
                if event.key == pygame.K_LEFT:
                    indice_botao -= 1
                
                if event.key == pygame.K_DOWN:
                    indice_botao += 2
                
                if event.key == pygame.K_UP:
                    indice_botao -= 2


                if event.key == K_z:
                    if indice_botao == 2:
                        return True
                    else:
                        return False
        

        if indice_botao > len(bt):
            indice_botao = 1
        elif indice_botao < 1:
            indice_botao = len(bt)
        
        
        for botao in bt:
            if not botao.desenha_cursor_por_indice(tela, indice_botao):
                botao.update()
                botao.desenhar(tela)
            #rect = botao.rect.center
            if botao.indice == 1:
                nome = fonte_texto.render("Aristoteles", False, 'white')
            elif botao.indice == 2:
                nome = fonte_texto.render("Platao", False, 'white')
            elif botao.indice == 3:
                nome = fonte_texto.render("Voltaire", False, 'white')
            else:
                nome = fonte_texto.render("Socrates", False, 'white')
            rect = nome.get_rect(center=botao.rect.center)
            tela.blit(nome, rect)



        pygame.display.update()    

def historia_parte2ruim():
    tela.blit(fundo_hst, (0,0))

    texto = fonte_texto.render("O que surgiu da escuridão os deixou atordoados: uma gigantesca cabeça de pedra.", False, 'white')
    texto1 = fonte_texto.render("Ao ficar diante do grupo, a poderosa criatura pareceu vacilar; talvez estivesse com", False, 'white')
    texto2 = fonte_texto.render("tanto medo deles quanto eles dela. Após um pequeno tempo de tensão e silêncio, o", False, 'white')
    texto3 = fonte_texto.render("monstro pareceu ceder e os atacou sem mais nem menos.", False, 'white')
    texto4 = fonte_texto.render("Já iniciando o combate, Dante não pôde deixar de pensar sobre o motivo do monstro", False, 'white')
    texto5 = fonte_texto.render("não os atacar de cara; parece que não esperava encontrar tantos guerreiros", False, 'white')
    texto6 = fonte_texto.render("reunidos.", False, 'white')
    texto7 = fonte_texto.render("Mas quem esperaria em um lugar como esse?", False, 'white')
    texto8 = fonte_texto.render("Aperte Z para continuar", False, 'white')

    tela.blit(texto, (20,100))
    tela.blit(texto1, (20,150))
    tela.blit(texto2, (20,200))
    tela.blit(texto3, (20,250))
    tela.blit(texto4, (20,300))
    tela.blit(texto5, (20,350))
    tela.blit(texto6, (20,400))
    tela.blit(texto7, (20,450))
    tela.blit(texto8, (700,700))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    return False
        pygame.display.update() 

def historia_part3bom():
    tela.blit(fundo_hst, (0,0))
    texto = fonte_texto.render("Apesar do exaustivo combate, nossos heróis saíram vitoriosos, deixando a grande", False, 'white')
    texto1 = fonte_texto.render("criatura fraca e derrotada.", False, 'white')
    texto2 = fonte_texto.render("Foi nesse momento que algo surpreendente aconteceu: ao invés de enlouquecer e", False, 'white')
    texto3 = fonte_texto.render("tentar lutar até a morte como as abominações, a criatura disse:", False, 'white')
    texto4 = fonte_texto.render("— Já faz muito tempo desde a última vez que alguém são esteve aqui, e mais tempo", False, 'white')
    texto5 = fonte_texto.render("ainda desde que fui reconhecido. Obrigado. Nossa luta foi apenas para testá-lo, já", False, 'white')
    texto6 = fonte_texto.render("que não vou lutar inutilmente por alguém fraco. Mas já que provou sua força, o", False, 'white')
    texto7 = fonte_texto.render('acompanharei em sua jornada, nobre alma.', False, 'white')
    texto8 = fonte_texto.render("E, com essa estranha reviravolta de eventos, o grupo finalmente descansou algum", False, 'white')
    texto9 = fonte_texto.render("tempo.", False, 'white')
    texto10 = fonte_texto.render("Aperte Z para continuar", False, 'white')

    tela.blit(texto, (20,100))
    tela.blit(texto1, (20,150))
    tela.blit(texto2, (20,200))
    tela.blit(texto3, (20,250))
    tela.blit(texto4, (20,300))
    tela.blit(texto5, (20,350))
    tela.blit(texto6, (20,400))
    tela.blit(texto7, (20,450))
    tela.blit(texto8, (20,500))
    tela.blit(texto9, (20,550))
    tela.blit(texto10, (700,700))


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    historia_part3final()
                    return
        pygame.display.update() 

def historia_part3ruim():
    tela.blit(fundo_hst, (0,0))
    texto = fonte_texto.render("A luta foi desgastante. Nossos guerreiros mal conseguiram vencer. A", False, 'white')
    texto1 = fonte_texto.render("criatura lutou ferozmente, principalmente ao fim da luta, onde pareceu perder", False, 'white')
    texto2 = fonte_texto.render("qualquer traço de sanidade, e atacou o grupo como mais uma das abominações,", False, 'white')
    texto3 = fonte_texto.render("antes de ter sua alma expurgada.", False, 'white')
    texto4 = fonte_texto.render("E, dessa forma, o grupo descansou, não suportando mais as intermináveis ondas de", False, 'white')
    texto5 = fonte_texto.render("batalhas sucessivas.", False, 'white')
    texto6 = fonte_texto.render("Aperte Z para continuar", False, 'white')


    tela.blit(texto, (20,100))
    tela.blit(texto1, (20,150))
    tela.blit(texto2, (20,200))
    tela.blit(texto3, (20,250))
    tela.blit(texto4, (20,300))
    tela.blit(texto5, (20,350))
    tela.blit(texto6, (700,700))



    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    historia_part3final()
                    return
        pygame.display.update() 

def historia_part3final():
    tela.blit(fundo_hst, (0,0))

    texto = fonte_texto.render("Alguns dias depois, ou algo do tipo, já que no Limbo não há luz natural, apenas", False, 'white')
    texto1 = fonte_texto.render("escuridão eterna. Dante passou a refletir sobre os acontecimentos recentes: o", False, 'white')
    texto2 = fonte_texto.render("aumento repentino da ferocidade das abominações, o encontro com almas anormais,", False, 'white')
    texto3 = fonte_texto.render("até mesmo para o Inferno.", False, 'white')
    texto4 = fonte_texto.render("Algo não estava certo, e ele podia sentir. Uma nova energia havia se aproximado deles", False, 'white')
    texto5 = fonte_texto.render("nos últimos dias, pouco a pouco, algo que contrariava o sagrado.", False, 'white')
    texto6 = fonte_texto.render("Depois de mais muitos segundos, a energia ficou exponencialmente maior, mais", False, 'white')
    texto7 = fonte_texto.render("agressiva, e então, de repente... Como uma tempestade que traz sofrimento, morte e", False, 'white')
    texto8 = fonte_texto.render("desgraça, ele surgiu: Lúcifer, o governante do Inferno. E com ele, estava Beatriz.", False, 'white')
    texto9 = fonte_texto.render("— Você tem feito uma grande bagunça no meu reino, e tudo por causa de uma", False, 'white')
    texto10 = fonte_texto.render("única alma.", False, 'red')
    texto11 = fonte_texto.render("Mas essa alma me pertence, e agora, eu vou matá-lo, enquanto ela assiste, e", False, 'white')
    texto12 = fonte_texto.render("então, terei sua alma também.", False, 'red')
    texto13 = fonte_texto.render("Aperte Z para continuar", False, 'white')

    tela.blit(texto, (20,70))
    tela.blit(texto1, (20,120))
    tela.blit(texto2, (20,170))
    tela.blit(texto3, (20,220))
    tela.blit(texto4, (20,270))
    tela.blit(texto5, (20,320))
    tela.blit(texto6, (20,370))
    tela.blit(texto7, (20,420))
    tela.blit(texto8, (20,470))
    tela.blit(texto9, (20,520))
    tela.blit(texto10, (20,570))
    tela.blit(texto11, (20,620))
    tela.blit(texto12, (20,670))
    tela.blit(texto13, (700,720))


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    return
        pygame.display.update()

def historia_part_final():
    tela.blit(fundo_hst, (0,0))
    texto = fonte_texto.render("Foi uma luta difícil, a mais difícil que Dante já travou; parecia impossível. Como ele", False, 'white')
    texto2 = fonte_texto.render("poderia derrotar uma divindade da morte que regia o próprio Inferno?", False, 'white')
    texto3 = fonte_texto.render("Mas Lúcifer cometeu um erro: ele trouxe Beatriz, o motivo pelo qual Dante desceu", False, 'white')
    texto4 = fonte_texto.render("até o lugar onde homem nenhum pisaria por vontade própria, exceto ele. Dante não se", False, 'white')
    texto5 = fonte_texto.render("permitiria perder tão perto de tê-la de novo... e ele não perdeu.", False, 'white')
    texto6 = fonte_texto.render("Após um combate digno das mais inacreditáveis lendas, Dante enfraqueceu o", False, 'white')
    texto7 = fonte_texto.render("Demônio o suficiente para que ele não pudesse mais permanecer ali, sendo obrigado", False, 'white')
    texto8 = fonte_texto.render("a voltar à sua prisão de gelo, no local mais profundo do Inferno.", False, 'white')
    texto9 = fonte_texto.render("Vitorioso, e cansado daquele lugar, Dante recuperou sua amada e retornou ao mundo", False, 'yellow')
    texto10 = fonte_texto.render("dos vivos, onde ambos pertenciam.", False, 'yellow')
    texto11 = fonte_texto.render("Aperte Z para ir ao Menu", False, 'white')

    tela.blit(texto, (20,100))
    tela.blit(texto2, (20,150))
    tela.blit(texto3, (20,200))
    tela.blit(texto4, (20,250))
    tela.blit(texto5, (20,300))
    tela.blit(texto6, (20,350))
    tela.blit(texto7, (20,400))
    tela.blit(texto8, (20,450))
    tela.blit(texto9, (20,500))
    tela.blit(texto10, (20,550))
    tela.blit(texto11, (700,700))


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_z:
                    return False
        pygame.display.update()

def define_dificuldade(dif):
    dificil = botao.Botao("botao_preto", 0, 0, 1, 0, 1, cursor_jogar, None)
    dificil.rect.center = pygame.display.get_surface().get_rect().center
    dificil.rect.y -= 100
    normal = botao.Botao("botao_preto", 0, 0, 1, 0, 2, cursor_jogar, None)
    normal.rect.center = pygame.display.get_surface().get_rect().center

    texto = fonte_texto.render("Selecione a Dificuldade", False, 'white')
    rect = texto.get_rect(center=dificil.rect.center)
    rect.y += 300
    tela.blit(texto, rect)

    indice_dificuldade = 1
    t_dificil = fonte_texto.render("Dificil", False, 'white')
    rect1 = t_dificil.get_rect(center=dificil.rect.center)

    t_normal = fonte_texto.render("Normal", False, 'white')
    rect2 = t_normal.get_rect(center=normal.rect.center)

    


    while True:

        if indice_dificuldade > 2:
            indice_dificuldade = 1
        if indice_dificuldade < 1:
            indice_dificuldade = 2
        
        dificil.desenhar(tela)
        normal.desenhar(tela)
        dificil.desenha_cursor_por_indice(tela, indice_dificuldade)
        normal.desenha_cursor_por_indice(tela, indice_dificuldade)
        tela.blit(t_dificil, rect1)
        tela.blit(t_normal, rect2)
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return dif 
                
                if event.key == pygame.K_UP:
                    indice_dificuldade += 1
                
                if event.key == pygame.K_DOWN:
                    indice_dificuldade -= 1

                if event.key == pygame.K_z:
                    som_selecionado.play()
                    if indice_dificuldade == 1:
                        return False
                    else:
                        return True
        pygame.display.update()

##################MAIN###############
pygame.init()

clock = pygame.time.Clock()
fps = 60

painel =  256
largura = 1024 
altura = 512 + painel
tela = pygame.display.set_mode((largura, altura))

pygame.display.set_caption("Inferno")

#musicas de fundo
msc_menu = 'som\Dragons Dogma Dark Arisen [Main Title Theme].mp3'
msc_leitura = "som\Dragon's_Dogma_1.mp3"
msc_final = "som\Dragon's_Dogma2.mp3"
msc_luta = "som\The Elder Scrolls V - Skyrim - Combat #1 [Dicrp9rYfmU].mp3"
pygame.mixer.music.load(msc_menu)
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

#SFX
som_corte = pygame.mixer.Sound("som/espada.wav") 
som_corte.set_volume(0.7)

som_garra = pygame.mixer.Sound("som/garra.wav") 
som_garra.set_volume(0.3)

som_selecionado = pygame.mixer.Sound("som/select_sound.wav") 
som_selecionado.set_volume(0.4)

som_amongus = pygame.mixer.Sound("som/_amongus.wav") 
som_amongus.set_volume(0.7)

som_morte = pygame.mixer.Sound("som/morreu.mp3") 
som_morte.set_volume(0.7)

som_toxico = pygame.mixer.Sound("som/toxico.wav") 
som_toxico.set_volume(0.5)

som_buff = pygame.mixer.Sound("som/buff.wav") 
som_buff.set_volume(0.5)


    #inicializa fonte 
fonte_texto = pygame.font.Font("fontes/pixel.ttf", 20)
fonte_titulo = pygame.font.Font("fontes/pixel.ttf", 30)
fonte_texto_pequeno = pygame.font.Font("fontes/pixel.ttf", 15)
verde = (0, 255, 0)
azul = (0, 0, 255)
vermelho = (255, 0, 0)
amarelo = (255, 255, 0)
laranja = (255, 165, 0)
branco = (255, 255, 255)
preto = (0, 0, 0)

    #carregar imagens de fundo, botao de jogar e cursor
fundo_menu = pygame.image.load("imagens/fundo/fundo_menu.png").convert_alpha()
fundo_info = pygame.image.load("imagens/fundo/fundo_menu_escrita.png").convert_alpha()
fundo_hst = pygame.image.load("imagens/fundo/fundo_historia.png").convert_alpha()
fundo_morte = pygame.image.load("imagens/fundo/fundo_morte.png").convert_alpha()
cursor = pygame.image.load("imagens/outros/cursor/cursor.png").convert_alpha()
cursor = pygame.transform.scale(cursor, (32, 32))
img_bt_iniciar_premido = pygame.image.load("imagens/outros/botoes/botao_iniciar/botao_iniciar_primido.png").convert_alpha()
img_bt_iniciar = pygame.image.load("imagens/outros/botoes/botao_iniciar/botao_iniciar.png").convert_alpha()

    #carregar imagens efeitos
efeito_confuso = efeitos.Efeito("efeito_confuso", 0, 0, 9, 60)
efeito_toxico = efeitos.Efeito("efeito_toxico", 0, 0, 1, 30)
efeito_veneno = efeitos.Efeito("efeito_veneno", 0, 0, 1, 30)
efeito_garra = efeitos.Efeito("efeito_garra", 0, 0, 14, 30)
efeito_corte = efeitos.Efeito("efeito_corte", 0, 0, 9, 50)
efeito_reduz_defesa = efeitos.Efeito("efeito_reduz_defesa", 0, 0, 1, 30)
efeito_mais_ataque = efeitos.Efeito("efeito_mais_ataque", 0, 0, 1, 30)
efeito_mais_defesa = efeitos.Efeito("efeito_mais_defesa", 0, 0, 1, 30)

    #criar botao jogar
cursor_jogar = pygame.image.load("imagens/outros/botoes/botao_jogar/cursor_jogar.png").convert_alpha()
indice = 1
bt_jogar = botao.Botao("botao_preto", (largura/2)-(64), 680, 1, 80, 1, cursor_jogar, None)#ta certinho, nao mexe nos numeros magicos
rect = bt_jogar.rect
bt_info = botao.Botao("botao_preto", rect.right + 10, 680, 1, 0, 2, cursor_jogar)
bt_dificuldade = botao.Botao("botao_preto", rect.left, 680, 1, 0, 3, cursor_jogar, None)
i = bt_dificuldade.rect
bt_dificuldade.rect.right = i.left - 10

dificuldade = True


posicoes = [(450,380), (280,380), (120,380)]

    #criar personagens
dante = personagens.Personagens(450, 400, "dante", 100, 25, 12, 5, 6, 8, 150, 1, "Dante")
suporte = personagens.Personagens(310, 380, "suporte", 70, 12, 7, 3, 10, 8, 150, 1, "Shard")
debuff = personagens.Personagens(120, 380, "debuff", 70, 12, 9, 4, 10, 8, 150, 1, "Haze")
amongus = personagens.Personagens(600, 400, "amongus", 150, 17, 12, 6, 6, 6, 150, 1, "Amongus")
plato_aliado = personagens.Personagens(800, 320, "plato_aliado", 200, 25, 10, 4, 10, 16, 150, 1, "Plato")

    #cria ataques e poderes
habilidades_dante = [
    ataques.Ataques("Sacada", dante.ataque, 0, 'ataque', None),
    ataques.Ataques("Golpe Divino", dante.ataque*1.5, 2, 'ataque', None),
    ataques.Ataques("Corte", dante.ataque*0.6, 3, 'ataque', 'area'),
    ataques.Ataques("Oração", 6, 3, 'suporte', 'cura')
]
dante.habilidades = habilidades_dante

habilidades_suporte = [
    ataques.Ataques("Julgamento", suporte.ataque, 0, 'ataque', None),
    ataques.Ataques("Resplandecer", 10, 4, 'suporte', 'cura'),    
    ataques.Ataques("Escudo de Luz", 8, 2, 'suporte', 'aumenta_defesa'),
    ataques.Ataques("Brilho Divino", 8, 4, 'suporte', 'aumenta_ataque')
]
suporte.habilidades = habilidades_suporte

habilidades_debuff = [
    ataques.Ataques("Infernum", debuff.ataque, 0, 'ataque', None),
    ataques.Ataques("Heresia", 0, 3, 'debuff', 'confusao'),
    ataques.Ataques("Fumaça", 10, 4, 'debuff', 'intoxicacao'),
    ataques.Ataques("Neblina", 6, 2, 'debuff', 'reduz_defesa')
]
debuff.habilidades = habilidades_debuff

habilidades_amongus = [
    ataques.Ataques("Facada", amongus.ataque, 0, 'ataque', None),
    ataques.Ataques("Sabotagem", 6, 4, 'debuff', 'intoxicacao'),
    ataques.Ataques("Ejeção", amongus.ataque*0.6, 4, 'ataque', None),
    ataques.Ataques("Foi o vermelho", 0, 3, 'debuff', 'confusao'),

]
amongus.habilidades = habilidades_amongus

    #cria inimigos
boss = personagens.Personagens(780, 250, "boss", 350, 30, 15, 2, 14, 27, 150, 0, "Lúcifer")
plato = personagens.Personagens(800, 320, "plato", 200, 25, 10, 4, 10, 16, 150, 0, "Plato")
inimigo1 = personagens.Personagens(700, 350, "limbo_inimigoa", 80, 10, 5, 3, 4, 12, 150, 0, "Sombra 1")
inimigo2 = personagens.Personagens(800, 360, "limbo_inimigob", 60, 8, 3, 4, 6, 8, 150, 0, "Sombra 2")
inimigo3 = personagens.Personagens(860, 350, "limbo_inimigoc", 100, 15, 6, 2, 10, 1, 150, 0, "Sombra 3")
    #cria ataques inimigos
habilidade_plato = [
    ataques.Ataques("Cabeçada", plato.ataque*1.5, 2, 'ataque', None),
    ataques.Ataques("Duvida", plato.ataque, 4, 'debuff', 'confusao'),
    ataques.Ataques("Soco", plato.ataque, 0, 'ataque', None),
    ataques.Ataques("Ginastica", 20, 3, 'debuff', 'reduz_defesa')
]
plato.habilidades =  habilidade_plato
plato_aliado.habilidades = habilidade_plato

habilidades_inimigo1 = [
    ataques.Ataques("Garras", inimigo1.ataque, 0, 'ataque', None),
    ataques.Ataques("Chicote", inimigo1.ataque*0.6, 2, 'ataque', 'area'),
]
inimigo1.habilidades = habilidades_inimigo1

habilidades_inimigo2 = [
    ataques.Ataques("Garras", inimigo2.ataque, 0, 'ataque', None),
    ataques.Ataques("Escuridão", 0, 3, 'debuff', 'confusao'),
]
inimigo2.habilidades = habilidades_inimigo2

habilidades_inimigo3 = [
    ataques.Ataques("Garras", inimigo3.ataque, 0, 'ataque', None),
    ataques.Ataques("Vazio", 8, 4, 'debuff', 'intoxicacao'),
]
inimigo3.habilidades = habilidades_inimigo3

habilidade_boss = [
    ataques.Ataques("Garras", boss.ataque, 0, 'ataque', None),
    ataques.Ataques("Regente", 4, 2, 'debuff', 'reduz_defesa'),
    ataques.Ataques("Traição", 0, 3, 'debuff', 'confusao'),
    ataques.Ataques("Pecado", boss.ataque*2, 4, 'ataque', None),
]
boss.habilidades = habilidade_boss


    #icones efeitos
icone_mais_ataque = pygame.image.load("imagens/outros/icones/icone_mais_ataque/icone_mais_ataque.png").convert_alpha()
icone_mais_defesa = pygame.image.load("imagens/outros/icones/icone_mais_defesa/icone_mais_defesa.png").convert_alpha()
icone_menos_defesa = pygame.image.load("imagens/outros/icones/icone_menos_defesa/icone_menos_defesa.png").convert_alpha()
icone_toxico = pygame.image.load("imagens/outros/icones/icone_toxico/icone_toxico.png").convert_alpha()
icone_toxico2 = pygame.image.load("imagens/outros/icones/icone_toxico/icone_toxico2.png").convert_alpha()
icone_veneno = pygame.image.load("imagens/outros/icones/icone_veneno/icone_veneno.png").convert_alpha()
icone_confuso = pygame.image.load("imagens/outros/icones/icone_confuso/icone_confuso.png").convert_alpha()

icones = {'aumenta_ataque':icone_mais_ataque, 'aumenta_defesa': icone_mais_defesa, 'reduz_defesa':icone_menos_defesa, 'intoxicacao':icone_toxico, 'intoxicacao2': icone_toxico2,'veneno': icone_veneno,'confusao' :icone_confuso}

dante.icone_efeitos = icones
suporte.icone_efeitos = icones
debuff.icone_efeitos = icones
amongus.icone_efeitos = icones
plato.icone_efeitos = icones
inimigo1.icone_efeitos = icones
inimigo2.icone_efeitos = icones
inimigo3.icone_efeitos = icones
boss.icone_efeitos = icones
plato_aliado.icone_efeitos = icones

    #cria icones de personagens
dante_icone = pygame.image.load("imagens/personagens/dante/dante_icon.png").convert_alpha()
suporte_icone = pygame.image.load("imagens/personagens/suporte/suporte_icon.png").convert_alpha()
debuff_icone = pygame.image.load("imagens/personagens/debuff/debuff_icon.png").convert_alpha()
amongus_icone = pygame.image.load("imagens/personagens/amongus/amongus_icon.png").convert_alpha()

    #criaçação dos botoes de seleção de personagem
bt_dante = botao.Botao("botao_selecao", 100, 40, 1, 1, 1, cursor, personagem=dante, icone=dante_icone)
bt_suporte = botao.Botao("botao_selecao", 100, 210, 1, 1, 2, cursor, personagem=suporte, icone=suporte_icone)
bt_debuff = botao.Botao("botao_selecao", 100, 380, 1, 1, 3, cursor, personagem=debuff, icone=debuff_icone)
bt_amongus = botao.Botao("botao_selecao", 100, 550, 1, 1, 4,  cursor, personagem=amongus, icone=amongus_icone)
    #botao interação com platao

img_botao_platao_selecionado = pygame.image.load("imagens/outros/botoes/botao_platao_selecionado/botao_platao_selecionado.png").convert_alpha()
bt_platao1 = botao.Botao("botao_platao", 50, 470, 1, 1, 1, img_botao_platao_selecionado)
bt_platao2 = botao.Botao("botao_platao", 250, 470, 1, 1, 2, img_botao_platao_selecionado)
bt_platao3 = botao.Botao("botao_platao", 50, 570, 1, 1, 3, img_botao_platao_selecionado)
bt_platao4 = botao.Botao("botao_platao", 250, 570, 1, 1, 4, img_botao_platao_selecionado)


bt_iniciar = botao.Botao("botao_iniciar", 820, 650, 1, 1, 4, cursor)

seta_alvo = botao.Botao("botao_personagem_selecionado", 0, 0, 10, 100,0)
seta_atacando = botao.Botao("botao_personagem_atacante", 0, 0, 12, 100,0)


botoes_personagens = [bt_dante, bt_suporte, bt_debuff, bt_iniciar]

    #botoes para os ataques
img_botao_ataque_selecionado = pygame.image.load("imagens/outros/botoes/botao_ataque_selecionado/botao_ataque_selecionado.png").convert_alpha()
botao_ataque1 = botao.Botao("botao_ataque", 80, 515, 1, 1, 1, img_botao_ataque_selecionado)
botao_ataque2 = botao.Botao("botao_ataque", 280, 515, 1, 1, 2, img_botao_ataque_selecionado)
botao_ataque3 = botao.Botao("botao_ataque", 80, 645, 1, 1, 3, img_botao_ataque_selecionado)
botao_ataque4 = botao.Botao("botao_ataque", 280, 645, 1, 1, 4, img_botao_ataque_selecionado)

botoes_ataque = [botao_ataque1, botao_ataque2, botao_ataque3, botao_ataque4]

personagens_selecionados = []

instrucao_entrar = fonte_texto.render("Pressione Z para jogar", True, (255, 255, 255))
coordenadas_escrita =  ((largura/2)-130, 600)

pressionou = False

    #loop do jogo
jogo_rodando = True
while jogo_rodando:
    clock.tick(fps)

    #tela inicial
    tela.blit(fundo_menu, (0, 0))
    
    #botao jogar e cursor
    if indice > 3:
        indice = 1
    if indice < 1:
        indice = 3

    bt_jogar.desenhar(tela) 
    jogar = fonte_texto.render("Jogar", False, 'white')
    rect = jogar.get_rect(center=bt_jogar.rect.center)
    tela.blit(jogar,rect)

    bt_info.desenhar(tela)
    info = fonte_texto.render("Info", False, 'white')
    rect = info.get_rect(center=bt_info.rect.center)
    tela.blit(info, rect)
    
    bt_dificuldade.desenhar(tela)
    dif = fonte_texto.render("Dificuldade", False, 'white')
    rect = dif.get_rect(center=bt_dificuldade.rect.center)
    tela.blit(dif, rect)


    bt_jogar.desenha_cursor_por_indice(tela, indice) 
    bt_info.desenha_cursor_por_indice(tela, indice)
    bt_dificuldade.desenha_cursor_por_indice(tela, indice)

    tela.blit(instrucao_entrar, coordenadas_escrita)


    #espera até entrar na seleçao de personagem
    for event in pygame.event.get():
        if event.type == KEYDOWN:
            if event.key == K_RIGHT:
                indice += 1
            if event.key == K_LEFT:
                indice -= 1
            if event.key == K_z:
                pressionou = True
        if event.type == QUIT:
            jogo_rodando = False
            pygame.quit()
            exit()
    
    if pressionou:
        som_selecionado.play()
        if indice == 1:
            #Volta os estatos ao normal
            dante.revive()
            suporte.revive()
            debuff.revive()
            amongus.revive()
            plato.revive()
            plato_aliado.revive()
            inimigo1.revive()
            inimigo2.revive()
            inimigo3.revive()
            boss.revive()
            pygame.mixer.music.fadeout(1000)
            selecao_personagem()
            pygame.mixer.music.play(-1)
        elif indice == 2:
            tela.blit(fundo_info, (0, 0))
            informacoes_jogo()

        else:
            tela.blit(fundo_info, (0, 0))
            dificuldade = define_dificuldade(dificuldade)

        pressionou = False

    pygame.display.update()


   