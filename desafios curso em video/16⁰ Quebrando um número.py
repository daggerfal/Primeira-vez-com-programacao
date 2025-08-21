# crie um programa que leia um número qualquer pelo teclado e mostre sua porção inteira.

from math import trunc

n1 = float(input('digite um numero: '))
print(f'o numero {n1} tem a parte inteira {trunc(n1)}')

# ou

num1 = float(input('digite um numero: '))
print(f'o numero {num1} tem a parte inteira {int(num1)}')