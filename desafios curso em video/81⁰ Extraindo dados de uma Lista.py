# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, mostre:
# A) Quantos números foram digitados.
# B) A lista de valores, ordenada de forma decrescente.
# C) Se o valor 5 foi digitado e está ou não 

lista = []

while True:

    lista.append(int(input('digite seu número: ')))
    
    con = ' '
    while con not in 'SN':
        con = str(input('quer continuar [S/N]: ')).upper()[0].strip()
    if con == 'N':
        print('programa encerrado')
        break

print(lista)
print(f'foram digitados {len(lista)} números')

lista.sort(reverse=True)

print(f'os números digitados de forma decrescente são: {lista}')

if 5 in lista:
    print(f'sua lista tem pelo menos um 5 na posição {lista.index(5)+1}')
else:
    print('sua lista não possui 5')