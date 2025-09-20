# Jogo de apostas
# Saldo Inicial
# Jogos para ganhar dinheiro
# Apostas Esportivas
# Tudo ficticio
import random
# --------------------------------------------------------

#Imports
from random import *
from time import sleep
from playsound import playsound
import pygame
import informacoes_esportivas
import datetime



# Varíaveis
saldo_inicial = False
global saldo
saldo = 0
cpf_gerar = randint(0, 9)
cpf_gerar = str(cpf_gerar)
print("O Nome pode ser ficticio!")
sleep(2)
nome = str(input("Digite seu nome: "))
escolha = 0
print(f"""
👤 Seu Nome: {nome}
""")
saldo += 100
ja_abriu_aposta = False

# Funções

def Adm():

    global saldo
    print("------Painel de Administrador-------\n")

    print("""Você deseja:
    [1] Alterar o Saldo
    [2] Retornar ao jogo normalmente""")

    escolha_adm = int(input("Digite sua escolha: "))
    if escolha_adm == 1:
        saldo_novo = int(input("Digite o valor do saldo novo: "))
        saldo += saldo_novo
    if escolha_adm == 2:
        pass

def Diminuir_Saldo(quanto : int):
    global saldo
    saldo -= quanto
    

def Saldo():
    global saldo
    print(f"Seu saldo é de 💰 R${saldo}")

def Apostas_Comuns():
    global saldo
    aposta_print = """
    [1] Fazer aposta de 50R$
    [2] Apostar Tudo
    [3] Aposta Personalizada.
"""

    print(aposta_print)

    escolha_aposta = int(input("Digite sua escolha: "))
    if escolha_aposta == 1:
        if saldo >= 50:
            print("Você possui saldo suficiente!")
            print(f"""Informações:
                💰 {saldo}R$ """)

            ia_escolhe = randint(0, 10)
            print("AGUARDANDO O RESULTADO...")
            sleep(2)
            print("resultado pronto")
            sleep(1.5)

            if ia_escolhe <= 4:
                print("Você PERDEU❌!")
                Diminuir_Saldo(50)
                print(f"Nosssa! sua chance foi de {ia_escolhe} para 10.")
            elif ia_escolhe >= 8 and ia_escolhe <= 10:
                print("Você ganhou!!! BONUS! 💰💰")
                saldo += 50 * 3
            elif ia_escolhe <= 5 and ia_escolhe <= 7:
                print("VOCÊ GANHOU! 💰💰")
                saldo += 50 * 2

        elif saldo < 50:
            print("Você não tem saldo suficiente.")
            print(f"""Informações
                  """)
    if escolha_aposta == 2:
        global ja_abriu_aposta
        print("Você escolheu apostar TUDO!")

        sleep(0.5)
        if ja_abriu_aposta == False:
            for c in informacoes_esportivas.alerta:
                print(c)
                sleep(1)
                ja_abriu_aposta = True
            else:
                pass
        escolha_sla = str(input("Confirme sua resposta[S/N]: ")).upper()

        match escolha_sla:
            case "S":
                print("Jogo Iniciando...")
                ia_escolhe_tudo = 0

                if saldo >= 1 and saldo <= 250:
                    ia_escolhe_tudo = 0
                    print("VAMOS AO RESULTADO!")
                    if ia_escolhe_tudo <= 25:
                        print("Esperando o resultado")
                        sleep(2)
                        print("RESULTADO ADQUIRIDO!")
                        sleep(1.5)

                        print("Você GANHOU!, calculando quantia ganhada")
                        sleep(1.5)
                        print(f"Você Ganhou {ia_escolhe_tudo + saldo / 2}R$💰💰")
                        print("Adicionando dinheiro a sua carteira!")
                        sleep(1.5)
                        saldo += ia_escolhe_tudo + saldo
                    else:
                        print("Você PERDEUU!❌❌")
                        sleep(1.5)
                        print(f"Voce perdeu {ia_escolhe_tudo + saldo / 2}R$!")
                        print("Removendo dinheiro da carteira...")
                        sleep(1.5)
                        saldo -= ia_escolhe_tudo + saldo / 2
                if saldo >= 600:
                    ia_escolhe_tudo = randint(100, 250)
                    if ia_escolhe_tudo >= 100 and ia_escolhe_tudo <= 140:
                        print("Você...")
                        sleep(1.5)
                        print("Você PERDEU❌❌❌")
                        sleep(2.5)
                        print("Você perdeu! vamos calcular o quanto você perdeu...")
                        sleep(1.5)
                        print(f"Você perdeu {ia_escolhe_tudo}!")
                        saldo -= ia_escolhe_tudo + saldo / 2
                    elif ia_escolhe_tudo >= 141 and ia_escolhe_tudo <= 230:
                        print("Você...")
                        sleep(1.5)
                        print("VOCÊ GANHOU!💰💰💰")
                        sleep(2.5)
                        print("Calculando seu ganho...")
                        sleep(2)
                        valor_retirado2 = ia_escolhe_tudo * 2 - 76
                        saldo += valor_retirado2
                        print(f"Seu ganho foi de {valor_retirado2}")

            case "N":
                print("Resposta capturada: NÃO. \n")
            case _:
                print("Escolha invalida! \n")
    if escolha_aposta == 3:

        print("Bem-Vindo as apostas personalizadas!")
        sleep(1)
        print("Aqui, você ira escolher o valor que deseja apostar!")
        sleep(2)
        print("O multiplicador é aleatorio aqui, tudo depende da sua sorte!")

        sleep(1)
        escolha_personalizada = int(input("Digite o valor que deseja apostar: "))

        multiplicador = round(uniform(1.0, 30.0), 2)
        print(f"O multiplicador escolhido foi de {multiplicador:.2f}.x")
        print("Deseja prosseguir para o resultado? ")
        escolha_final2 = str(input("S/N? ")).upper()
        luck = randint(0, 10)
        if escolha_personalizada > saldo:
            print("Você não possui esse dinheiro!")

        match escolha_final2:
            case "S":
                print("Calculando sua sorte...")
                if luck < 5:
                    print("Você PERDEU! será retirado da sua conta o valor apostado é o multiplicador")
                    sleep(1)
                    valor_retirado = escolha_personalizada * multiplicador
                    saldo = saldo - valor_retirado

                elif luck >= 5:
                    print("Você GANHOU! o valor sera adicionado a sua conta!")
                    sleep(1)
                saldo += escolha_personalizada * multiplicador





def Apostas_Esportivas():
    global saldo

    print("Você iniciou!")
    pygame.init()
    pygame.mixer.init()
    pygame.mixer_music.load("D:/SimuladordePenalti/PenaltiFIles/corinthians.mp3")
    pygame.mixer.music.play()
    sleep(3.5)
    pygame.mixer.music.stop()
    print(informacoes_esportivas.times_printar)
    escolha_de_time = int(input("Escolha seu time: "))
    time_escolhido = ""
    match escolha_de_time:
        case 1:
            print("Você escolheu o Corinthians!")
            time_escolhido = "Corinthians"
        case 2:
            print("Você escolheu o Palmeiras")
            time_escolhido = "Palmeiras"
        case 3:
            time_escolhido = "Flamengo"
            print("Você escolheu o Flamengo")
        case 4:
            time_escolhido = "Atletico MG"
            print("Você escolheu o Atletico MG")
        case 5:
            time_escolhido = "Bahia"
            print("Você escolheu o bahia")
        case _:
            print("Opção Invalida!")
    informacoes_esportivas.times.remove(time_escolhido)
    print(f"Seu time é o {time_escolhido}")

    competicoes = ["Brasileirão Série A", "Copa do Brasil BETANO"]
    meu_times = informacoes_esportivas.times
    sla = choice(competicoes)
    time_adversario = choice(meu_times)
    sleep(1)
    print(f"""Seu Cartão de Aposta:
            🏆 - {sla}
            ⚽ - {time_escolhido} x {time_adversario}""")
    print(f"Seu saldo é de {saldo}")
    sleep(1.5)

    sleep(1.0)
    try:
        escolha_de_aposta = int(input("Quanto você quer apostar? "))

    except ValueError:
        print("Você não digitou um número certo")
    if escolha_de_aposta >= saldo:
        print("PEEE🚨 você não possui esse saldo!")
        exit()
    else:
        pass
    gols_casa = randint(0, 4)
    gols_fora = randint(0, 4)
    print("⚽ Partida Finalizada!")
    odds = uniform(1.5, 8.0)
    sleep(1.0)
    if gols_casa >= gols_fora:
        print("O time que você apostou ganhou!")
        print(f"{time_escolhido} {gols_casa} x {gols_fora} {time_adversario}")
        print("calculando seu ganho...")
        sleep(1)

        saldo += escolha_de_aposta * odds / 2
        saldo = int(saldo)
    elif gols_fora >= gols_casa:
        print("O time que você apostou perdeu!")
        sleep(1)
        print(f"{time_adversario} {gols_fora} x {gols_casa} {time_escolhido}")
        print("calculando seu saldo...")
        sleep(1)
    elif gols_fora == gols_casa:
        print("OCORREU UM EMPATE!")
        result = odds / 1.5
        sleep(1)
        saldo += result
        print(f"Ambos ganharam uma quantia!")

        saldo -= escolha_de_aposta * odds / 2
        saldo = int(saldo)



if nome == "adm2023":
    Adm()

while True:
    sleep(1)
    print("""
    [1] Ver Saldo
    [2] Apostas Comuns
    [3] Apostas Esportivas
    [4] Encerrar Programa.  
    """)
    escolha = int(input("Digite sua escolha: "))
    if escolha == 1:
        Saldo()
    elif escolha == 2:
        Apostas_Comuns()
    elif escolha == 3:
        Apostas_Esportivas()
    elif escolha == 4:
            break
print("Jogo Finalizado")
print("""Deseja ver suas estatisticas?
            [1] Sim
            [2] Apenas finalizar o jogo.""")

escolha_final = int(input("Digite sua escolha: "))
if escolha_final == 1:
    print("ESTATISTICAS!\n")
    sleep(1.5)
    dif = saldo - 100
    print(f"""
Seu saldo inicial foi de 100R$ é agora, seu saldo é de {saldo}!""")
    if saldo < 0:
        print(f"Você está negativo, você perdeu o jogo!")


