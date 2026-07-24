def menu():
    while True:
        print('=== MENTE DE RAVI===')
        print('Menu Interativo')
        print()
        print('Bem-vindo à mente de Ravi')
        print()
        print("[1] - Novo Jogo")
        print("[2] - Como Jogar")
        print("[3] - Sair")

        opção = (input("escolha uma opção:"))
        
        if opção == "1":
            jogo()
        elif opção == "2":
            print("\nVocê entrou na mente de Ravi.")
            print("Suas escolhas mudam a história.\n")
        elif opção == "3":
            print("Até logo!")
