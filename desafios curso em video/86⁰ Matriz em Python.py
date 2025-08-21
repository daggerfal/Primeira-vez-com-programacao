# Crie um programa que declare uma matriz de dimensão 3×3
# e preencha com valores lidos pelo teclado.
# No final, mostre a matriz na tela,
# com a formatação correta.

num1 = int(input('digite o número: [0, 0]'))
num2 = int(input('digite o número: [0, 1]'))
num3 = int(input('digite o número: [0, 2]'))
num4 = int(input('digite o número: [1, 0]'))
num5 = int(input('digite o número: [1, 1]'))
num6 = int(input('digite o número: [1, 2]'))
num7 = int(input('digite o número: [2, 0]'))
num8 = int(input('digite o número: [2, 1]'))
num9 = int(input('digite o número: [2, 2]'))
print('======== Programa encerrado ========')

print(f'[ {num1:^5} ] [ {num2:^5} ] [ {num3:^5} ]')
print(f'[ {num4:^5} ] [ {num5:^5} ] [ {num6:^5} ]')
print(f'[ {num7:^5} ] [ {num8:^5} ] [ {num9:^5} ]')

#ou

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'digite um valor para [{l}, {c}]'))

print('======== Programa encerrado ========')
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()