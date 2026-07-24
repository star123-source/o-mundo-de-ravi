import time

def jogo():
        print("\n---O JOGO COMEÇOU---")
        # 

def menu():
    while True:
        print("=== MENTE DE RAVI===")
        print("Olá,Bem-vindo à mente de Ravi\n")
        print("Menu Interativo\n")
        print("[1] - Novo Jogo(Inicar como Vitor)")
        print("[2] - Como Jogar")
        print("[3] - Sair\n")

        opcao = input("escolha uma opção: ")
        
        if opcao == '1':
            print("\n-------------------------------------------------------------------------------------------------------------")
            print(" Você (Vitor) e Ravi estavam reunidos com mais dois amigos numa")
            print(" tarde tranquila de férias. Sobre a mesa estavam espalhadas cartas")
            print(" do Jogo da Memória.")
            print("\n — Ravi é a sua vez! — disse um dos amigos.")
            print(" Ravi olhou para as cartas por alguns segundos...")
            print("\n — O que eu preciso fazer mesmo?... Deixa para lá, não quero mais jogar...")
            print("\n Os amigos trocaram olhares. Você ficou pensando se Ravi estava")
            print(" apenas bravo ou cansado.")
            print("\n Naquela noite, você foi dormir com aquela cena na cabeça...")
            print(" Quando abre os olhos, não está mais em seu quarto...")
            print("--------------------------------------------------------------------------------------------------------------\n")

            time.sleep(2)
            print(" — Bem-vindo à mente de Ravi.\n")
            time.sleep(1)
            jogo()
            break

        elif opcao == '2':
            print("COMO JOGAR\n")
            print("Você entrou na mente de Ravi.\n")
            print("Suas escolhas mudam a história.\n")
            print("Digite o número correspondente à sua decisão quando solicitado.\n")
            time.sleep(2)
            
        elif opcao == '3':
                    print("/nAté logo, Vitor!") 
                    return False
        else:
              print("Opção inválida.\n")

if menu() != False:
        print("Você está em uma sala escura na mente de Ravi...")
        print("[1] - Explorar corredor das memórias")
        print("[2] - Procurar uma saída")
        print("[3] - Seguir voz desconhecida")


