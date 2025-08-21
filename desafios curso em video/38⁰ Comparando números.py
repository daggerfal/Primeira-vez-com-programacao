# escreva um programa que leia dois números inteiros e compare-os,
# mostrando na tela uma mensagem:

# - o primerio valor é maior
# - o segundo valor é maior
# - não existe valor maior, os dois são iguais.

n1 = int(input('coloque o seu 1⁰ número: '))
n2 = int(input('coloque o seu 2⁰ número: '))

if n1>n2:
    print(f'o primeiro número {n1}, é maior que o segundo: {n2}')
elif n2>n1:
    print(f'o segundo número {n2}, é maior que o primeiro: {n1}')
else:
    print('não existe numero maior')