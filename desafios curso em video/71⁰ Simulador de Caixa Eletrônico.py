# Crie um programa que simule o funcionamento de um caixa eletrônico. 
# No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro)
# e o programa vai informar quantas cédulas de cada valor serão entregues. OBS:

# considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.


print('''============ BANCO ============''')
sacar = int(input('digite quanto você quer sacar: R$'))
total = sacar

ced_total = 0
ced = 50
while True:
    if total >= ced:
        total -= ced
        ced_total += 1
    else:
        if ced_total > 0:
            print(f'total de {ced_total} cédulas de R${ced}')
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
           ced = 1
        ced_total = 0
        if total == 0:
            break