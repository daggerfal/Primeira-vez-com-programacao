# Aprimore o desafio anterior, mostrando no final:
# A) A soma de todos os valores pares digitados.
# B) A soma dos valores da terceira coluna.
# C) O maior valor da segunda linha.

soma = 0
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

if num1 % 2 == 0:
    soma += num1
if num2 % 2 == 0:
    soma += num2
if num3 % 2 == 0:
    soma += num3
if num4 % 2 == 0:
    soma += num4
if num5 % 2 == 0:
    soma += num5
if num6 % 2 == 0:
    soma += num6
if num7 % 2 == 0:
    soma += num7
if num8 % 2 == 0:
    soma += num8
if num9 % 2 == 0:
    soma += num9

print(f'A soma dos valores pares é de {soma}')
print(f'A soma da 3⁰ colona é {num3+num6+num9}')
if num4 > num5 and num4 > num6:
    print(f'O maior número da 2⁰ coluna é {num4}')
elif num5 > num4 and num5 > num6:
    print(f'O maior número da 2⁰ coluna é {num5}')
elif num6 > num4 and num6 > num5:
    print(f'O maior número da 2⁰ coluna é {num6}')


#ou

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
spar = mai = scol = 0
for l in range(0, 3):
    for c in range(0,3):
        matriz[l][c] = int(input(f'digite um valor para [{l}, {c}]'))

print('======== Programa encerrado ========')
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
        if matriz[l][c] % 2 == 0:
            spar += matriz[l][c]
    print()
print('=' * 30)
print(f'A soma dos valores pares são: {spar}.')
for l in range(0, 3):
    scol += matriz[l][2]
print(f'A soma dos valores da 3⁰ coluna é {scol}.')
for c in range(0, 3):
    if c == 0:
        mai = matriz[1][c]
    elif matriz[1][c] > mai:
        mai = matriz[1][c]
print(f'O maior valor da 2⁰ linha {mai}')