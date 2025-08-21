# Faça um programa que leia um número qualquer e mostre o seu fatorial. Exemplo:
# 5! = 5 x 4 x 3 x 2 x 1 = 120

from math import factorial

n = int(input('digite seu número: '))
f = factorial(n)

print(f'o fatorial do número {n} é {f}')

#ou

n = int(input('digite seu número: '))
c = n # c vai receber o número digitado pelo usuario
f = 1 # tem que começar com 1 por ser um acumulo de multiplicações
print(f'{n}! = ', end='')

while c > 0: # vai fazer c chegar até 1
    print(f'{c}', end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c # a variavel f vai ser multiplicada por todos os numeros anteriosres
    c -= 1 # vai tirando de 1 em 1 da variavel c
print(f'{f}') # mostra o resultado final
