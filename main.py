import time

def jogo():

    ajudou_brinquedos = False
    
    print("\n--- O JOGO COMEÇOU ---")
    print("Você está numa sala escura na mente de Ravi...")

    while True:
        print("=== CORREDOR PRINCIPAL ===\n")
        print("[1] - Entrar em Galhos do Pensamento (Sala 1)")
        print("[2] - Entrar na Sala das Memórias (Sala 2)")
        print("[3] - Seguir voz desconhecida (Sala 3)")
        print("[4] - Sair do Jogo\n")   

        sala = input("Escolha uma sala: ")
      
         # sala 1
        if sala == '1':
            print("Galhos do Pensamento")
            print("Você entra no setor da memória recente.")
            print("Nota-se uma série de aparelhos ramificados no teto e uma música que não sai da cabeça dele.")
            print("No centro, ele tenta organizar uma pilha de brinquedos por cores,")
            print("claramente nervoso com o barulho...")

            while True:
                print("O que deseja fazer?\n")
                print("[1] Conversar com Ravi")
                print("[2] Observar a sala")
                print("[3] Voltar ao corredor\n")

                acao = input("Escolha: ")

                if acao == "1":
                    print("\nRavi se assusta com a sua presença")
                    print("- QUE SUSTO! Ah é você Vitor essa música não para (╥﹏╥) \n")
                    print("- Bem melhor agora! ( ◜◡◝ )\n")
                    print("Quando o som fica alto parece que tudo acontece ao mesmo tempo...\n")

                elif acao == "2":
                    print("\nYou vê vários brinquedos espalhados pelo chão.")
                    print("Ravi começa a guardar os brinquedos.")
                    print("Mas para no meio do caminho ao ouvir um pássaro pela janela.")
                    print("Deseja ajudar Ravi a arrumar os brinquedos?\n")
                    print("[1] Sim, ajudar a organizar.")
                    print("[2] Não, deixar ele fazer sozinho.\n")

                    escolha_ajuda = input("Sua decisão: ")

                    if escolha_ajuda == "1":
                        ajudou_brinquedos = True
                        print("\nVocê pega um dinossauro laranja e coloca na estante junto com os outros.")
                        print("Uau! Você gosta mesmo de arrumar eles assim. Com mais esse já encheu a quinta fileira.\n")
                        print("Diz Ravi: - Desse jeito as coisas ficam melhor...")
                        print("Se eles ficam fora de ordem parece que alguma coisa está errada.\n")
                    else:
                        ajudou_brinquedos = False
                        print("\nVocê decide não mexer em nada.\n")
                        print("Ravi continua tenso ao empilhar os brinquedos com as mãos trêmulas.\n")
                        
                elif acao == "3":
                    print("\nVocê retorna ao corredor.\n")
                    break
                else:
                    print("\nOpção inválida! Escolha 1, 2 ou 3.\n")

        #sala 2
        elif sala == "2":
            print("\nVocê entrou em Sala das Memórias.")

            while True:
                print("O que deseja fazer?\n")
                print("[1] Observar memórias nas paredes")
                print("[2] Voltar ao corredor\n")

                acao = input("Escolha: ")

                if acao == "1":
                    if ajudou_brinquedos:
                        print("\nAs memórias na parede brilham com uma luz calorosa.")
                        print("Você vê uma lembrança de quando você e Ravi se conheceram.")
                        print("Como você ajudou com os brinquedos, a mente dele parece mais calorosa com você ( ◜◡◝ )\n")
                    else:
                        print("\nAs paredes parecem frias e distantes.")
                        print("As imagens estão borradas e com textos difíceis de enxergar...")
                        print("Talvez você devesse dar mais atenção ao Ravi em outras salas. (｡•́︿•̀｡)\n")
                                        
                elif acao == "2":
                    print("\nVocê retorna ao corredor.\n")
                    break 
                else:
                    print("\nOpção inválida! Escolha 1 ou 2.\n")

        # sala 3
        elif sala == '3':
            print("\nVocê ouve uma voz sussurrando ao longe...")
            if ajudou_brinquedos:
                print("\nA voz diz: 'Vitor... obrigado por não me deixar só...' ( ◜◡◝ )\n")
            else:
                print("\nUm silêncio assustador toma conta da sala... Ravi parece solitário. (｡•́︿•̀｡)\n")
            time.sleep(2)

        # ---Sair do jogo---
        elif sala == '4':
            print("Saindo da mente de Ravi...\n")
            while True:

                print("Deseja saber mais sobre os transtornos abordados?: \n")            
                print("[1] Sim!!")
                print("[2] Não, obrigado!\n")

                saber_mais = input("Escolha: ")
                        
                if saber_mais == "1":
                    print("O jogo foi desenvolvido com o objetivo de promover a conscientização sobre TDAH, autismo [TEA] e dislexia")
                    print("As situações apresentadas foram inspiradas em características que algumas pessoas podem vivenciar.")
                    print("Mas não representam todas as caracteristícas de quem tem TDAH, autismo ou dislexia.\n")
                    print("Como eles se manifestam no personagem Ravi?\n")
                    print("TDAH: Dificuldade em organizar seus brinquedos e se distraí facilmente.\n")
                    print("Autismo: Sensibilidade aos sons e preferência por padrões.\n")
                    print("Dislexia: Dificuldade em memorizar as cartas do jogo ou cansaço mental.\n")
                    print("Agora você saiu da mente de Ravi\n")
                    print("Talvez amanhã ele possa voltar a enfrentar desafios...\n")
                    print("Por isso é importante compreender e ajudar aqueles que enfrentam esses desafios.\n")
                    
                    menu()
                    break                 
                        
                elif saber_mais == "2":
                    print("Ok. Obrigado por jogar!\n")
                    menu()
                    break
            else:
                print("Opção inválida no corredor.\n")

# Menu Inicial
def menu():
    while True:
        print("=== A MENTE DE RAVI ===\n")
        print("Olá, Bem-vindo à mente de Ravi\n")
        print("Menu Interativo\n")
        print("[1] - Novo Jogo (Iniciar como Vitor)")
        print("[2] - Como Jogar")
        print("[3] - Sair\n")

        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            print("--------------------------------------------------------------------------------------------------------------\n")
            print(" Você (Vitor) e Ravi estavam reunidos com mais dois amigos numa tarde tranquila de férias.")
            print(" Sobre a mesa estavam espalhadas cartas do Jogo da Memória.")
            print("\n — Ravi é a sua vez! — disse um dos amigos.")
            print(" Ravi olhou para as cartas por alguns segundos...\n")
            print("Na carta aparece: PLANETA\n")
            print("Ravi lê baixinho:\n")
            print("Planta... não... planeta.")
            print("\n — O que eu preciso fazer mesmo?... Deixa para lá, não quero mais jogar...")
            print("\n Os amigos trocaram olhares. Você ficou pensando se Ravi estava apenas bravo ou cansado.")
            print("\n Naquela noite, você foi dormir com aquela cena na cabeça...")
            print(" Quando abre os olhos, não está mais em seu quarto...")
            print("--------------------------------------------------------------------------------------------------------------\n")

            time.sleep(2)
            print(" — Bem-vindo à mente de Ravi.\n")
            time.sleep(1)
            jogo()
            break

        elif opcao == '2':
            print("\nCOMO JOGAR\n")
            print("Você entrou na mente de Ravi.\n")
            print("Suas escolhas mudam a história.\n")
            print("Digite o número correspondente à sua decisão quando solicitado.\n")
            time.sleep(2)
            
        elif opcao == '3':
            print("Até logo, Vitor!\n") 
            return False
        else:
            print("Opção inválida.\n")

menu()
