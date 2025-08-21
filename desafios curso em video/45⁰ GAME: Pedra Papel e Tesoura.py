# crie um programa que faça o computador jogar jokenpô com você

from random import randint
from time import sleep

jogador = int(input('''======= dentre as opções: ========
[0] pedra
[1] papel
[2] tesolra
==================================
qual será sua escolha: '''))

if jogador != 0 and jogador != 1 and jogador != 2:
    exit()

itens = ('pedra', 'papel', 'tesoura')
maquina = randint(0, 2)

print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PÔ')

print(f'''---------------------------
computador escolheu {itens[maquina]}
jogador escolheu {itens[jogador]}
---------------------------''')
if jogador == maquina:
    print('Empate!')
if maquina == 0:
    if jogador == 1:
        print('JOGADOR GANHOU')
    elif jogador == 2:
        print('MAQUINA GANHOU')
    else:
        exit()
if maquina == 1:
    if jogador == 0:
        print('MAQUINA GANHOU')
    elif jogador == 2:
        print('JOGADOR GANHOU')
    else:
        exit()
if maquina == 2:
    if jogador == 0:
        print('JOGADOR GANHOU')
    elif jogador == 1:
        print('MAQUINA GANHOU')
    else:
        exit()