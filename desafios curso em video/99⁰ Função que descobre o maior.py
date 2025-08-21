# Faça um programa que tenha uma função chamada maior(),
# que receba vários parâmetros com valores inteiros.
# Seu programa tem que analisar todos os valores e
# dizer qual deles é o maior.

def maior(*num):

    print('='*65)
    print('Analisando os valores passados... ')
    maior = 0
    for c in num:
        print(c, end=' ')
        if maior < c:
            maior = c

    print(f'Foram informados {len(num)} valores ao todo')
    print(f'O maior número da é {maior}')
    print('='*65)

maior(146, 13, 22, 1000, 820, 1)
maior(10, 20, 30, 40, 50, 2000, 12, 21, 31)