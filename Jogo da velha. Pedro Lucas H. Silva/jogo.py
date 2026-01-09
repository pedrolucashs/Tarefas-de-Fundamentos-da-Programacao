import random

def exibir_tabuleiro(tabuleiro):
    for i in range(3):
        print(" | ".join(tabuleiro[i]))
        if i < 2:
            print("--+---+--")

def verificar_vencedor(tabuleiro, jogador):
    for i in range(3):
        if tabuleiro[i][0] == jogador and tabuleiro[i][1] == jogador and tabuleiro[i][2] == jogador:
            return True
    for i in range(3):
        if tabuleiro[0][i] == jogador and tabuleiro[1][i] == jogador and tabuleiro[2][i] == jogador:
            return True
    if tabuleiro[0][0] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][2] == jogador:
        return True
    if tabuleiro[0][2] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][0] == jogador:
        return True
    return False

def verificar_empate(tabuleiro):
    for linha in tabuleiro:
        for casa in linha:
            if casa == " ":
                return False
    return True

def movimento_computador(tabuleiro):
    while True:
        linha = random.randint(0, 2)
        coluna = random.randint(0, 2)
        if tabuleiro[linha][coluna] == " ":
            tabuleiro[linha][coluna] = "O"
            break

def movimento_humano(tabuleiro):
    while True:
        linha = input("Qual a linha? (1-3): ")
        coluna = input("Qual a coluna? (1-3): ")

        if not (linha.isdigit() and coluna.isdigit()):
            print("Entrada inválida, por favor insira números de 1 a 3.")
            continue

        linha = int(linha) - 1
        coluna = int(coluna) - 1

        if linha not in range(3) or coluna not in range(3):
            print("Posição inválida, por favor, digite novamente.")
            continue

        if tabuleiro[linha][coluna] != " ":
            print("Posição já está ocupada, por favor, digite novamente.")
            continue

        tabuleiro[linha][coluna] = "X"
        break

def criar_tabuleiro():
    tabuleiro = []
    for _ in range(3):
        linha = [" " for _ in range(3)]
        tabuleiro.append(linha)
    return tabuleiro

def jogar():
    print("Vamos começar nosso jogo da velha!")
    print(35*'-')
    tabuleiro = criar_tabuleiro()
    jogador_atual = "X" if random.choice([True, False]) else "O"
    
    while True:
        exibir_tabuleiro(tabuleiro)
        
        if jogador_atual == "X":
            print()
            print("Sua vez de jogar.")
            movimento_humano(tabuleiro)
        else:
            print()
            print("Vez do computador.")
            print()
            movimento_computador(tabuleiro)
        
        if verificar_vencedor(tabuleiro, jogador_atual):
            exibir_tabuleiro(tabuleiro)
            if jogador_atual == "X":
                print("Máquina: Não acredito, que droga, você ganhou!")
            else:
                print("Máquina: Uhuuu, ganhei, sou melhor que você!")
            break
        elif verificar_empate(tabuleiro):
            exibir_tabuleiro(tabuleiro)
            print("Acho que empatamos, hahaha!")
            break
        
        jogador_atual = "O" if jogador_atual == "X" else "X"

jogar()