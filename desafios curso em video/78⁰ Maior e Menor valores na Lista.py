# Faça um programa que leia 5 valores numéricos e guarde-os 
# em uma lista. No final, mostre qual foi o maior e o menor 
# valor digitado e as suas respectivas posições na lista.

num = []

for c in range(0, 5):
    num.append(int(input(f'digite o número da posição {c+1}⁰: ')))

print('='*50)
print(f'sua lista: {num}')

print(f'seu maior valor é {max(num)} e sua posição é ',end='')

for i, v in enumerate(num):
    if v == max(num):
        print(f'{i+1} ',end='')

print(f'\nseu menor valor é {min(num)} e sua posição é ', end='')

for i, v in enumerate(num):
    if v == min(num):
        print(f'{i+1} ', end='')
print()