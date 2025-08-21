# crie um programa que leia um número inteiro e mostre na tela se ele é par ou impar.

num = int(input('escreva seu nuemro: '))

descobridor = num % 2

if descobridor == 0:
    print(f'o número {num} é par')
else:
    print(f'o número {num} é impar')
