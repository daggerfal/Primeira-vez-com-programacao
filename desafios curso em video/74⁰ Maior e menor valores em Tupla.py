# Crie um programa que vai gerar cinco números aleatórios
# e colocar em uma tupla. Depois disso, mostre a listagem
# de números gerados e também indique o menor e o maior valor
# que estão na tupla.

from random import randint

num = randint(0,10), randint(0,10), randint(0,10), randint(0,10), randint(0,10)
print('os valores sorteados foram: ', end='')
for n in num:
    print(f'{n} ',end='')
print(f'\no maior valor é {max(num)}')
print(f'o menor valor foi de {min(num)}')