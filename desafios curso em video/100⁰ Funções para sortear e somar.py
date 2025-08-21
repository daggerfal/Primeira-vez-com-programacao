# Faça um programa que tenha uma lista chamada números
# e duas funções chamadas sorteia() e somaPar().
# A primeira função vai sortear 5 números e vai
# colocá-los dentro da lista e a segunda função vai mostrar
# a soma entre todos os valores pares sorteados pela função anterior.

from random import randint

def sorteio():
    
    print(f'Sorteando valores de uma lista:',end=' ')
    for _ in range(1, 6):
        numero.append(randint(1, 10))
    for c in numero:
        print(c, end=' , ')
    
    print('PRONTO!', end='')
    print()

def somarpar():
    soma = 0
    for c in numero:
        if c % 2 == 0:
            soma += c
    print(f'A lista de números é {numero} e a soma dos pares é', end=' ')
    print(soma, end='')
    print()

numero = list()
sorteio()
somarpar()
