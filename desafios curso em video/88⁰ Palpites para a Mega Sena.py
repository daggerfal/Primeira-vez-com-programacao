# Faça um programa que ajude um jogador da MEGA SENA
# a criar palpites.O programa vai perguntar quantos
# jogos serão gerados e vai sortear 6 números entre 1 e 60
# para cada jogo, cadastrando tudo em uma lista composta.

from random import sample
from time import sleep

numeros = list()
quantia = int(input('Quantos jogos você deseja fazer? '))

print(f'====== Sorteando {quantia}⁰ jogos ======')

for i in range(quantia):

    jogo = sample(range(1, 61), 6)
    numeros.append(sorted(jogo))
          
    print(f'{i+1}⁰ jogo: {numeros[-1]}')
    sleep(1)
print('=== Esses São Todos os números que eu sugiro ==='.title())

# ou

from random import randint
lista = list()
jogos = list()
print('-' * 30)
print('      JOGOS NA MEGA SENA       ')
print('-' * 30)
quant = int(input('Quantos jogos você quer que eu sorteie? \n'))
tot = 1
while tot <= quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print('='*3, f'SORTEANDO {quant} JOGOS', '='*3)
for i, l in enumerate(jogos):
    print(f'jogo {i+1}: {l}')